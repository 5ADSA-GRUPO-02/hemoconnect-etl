import psycopg2
from psycopg2.extras import execute_values
import sys
import os
import pandas as pd  # <--- IMPORT ADICIONADO AQUI

# Adiciona o diretório 'app' ao path para conseguir importar o config
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import DATABASE_URL

class HemoconnectLoader:
    def __init__(self):
        self.database_url = DATABASE_URL

    def conectar(self):
        return psycopg2.connect(self.database_url)

    def carregar_hemocentros(self, df):
        print(f"[LOAD] Iniciando carga de {len(df)} registros na tabela 'hemocentros'...")
        conexao = self.conectar()
        cursor = conexao.cursor()

        # Query de inserção com tratamento de conflito (atualiza se o cnes_codigo já existir)
        sql = """
            INSERT INTO hemocentros (
                cnes_codigo, nome, cnpj, email_institucional, responsavel, 
                registro_institucional, bairro, estado, esfera_administrativa, 
                possui_centro_cirurgico, atendimento_hospitalar, latitude, longitude
            ) VALUES %s
            ON CONFLICT (cnes_codigo) DO UPDATE SET
                nome = EXCLUDED.nome,
                possui_centro_cirurgico = EXCLUDED.possui_centro_cirurgico,
                atendimento_hospitalar = EXCLUDED.atendimento_hospitalar;
        """

        # Preparar tuplas para inserção em lote (batch)
        tuplas = []
        for row in df.itertuples(index=False):
            tuplas.append((
                str(row.cnes_codigo),
                str(row.nome),
                str(row.cnpj),
                str(row.email_institucional),
                str(row.responsavel),
                str(row.registro_institucional),
                str(row.bairro) if pd.notna(row.bairro) else None,
                str(row.estado) if pd.notna(row.estado) else None,
                str(row.esfera_administrativa) if pd.notna(row.esfera_administrativa) else None,
                bool(row.possui_centro_cirurgico),
                bool(row.atendimento_hospitalar),
                float(row.latitude) if pd.notna(row.latitude) else None,
                float(row.longitude) if pd.notna(row.longitude) else None
            ))

        try:
            execute_values(cursor, sql, tuplas, page_size=5000)
            conexao.commit()
            print("[LOAD] Carga de hemocentros concluída com sucesso no PostgreSQL!")
        except Exception as e:
            conexao.rollback()
            print(f"[ERROR] Erro ao carregar dados no banco: {e}")
        finally:
            cursor.close()
            conexao.close()

    def carregar_hemoprod(self, df):
        print(f"[LOAD] Iniciando carga de {len(df)} registros na tabela 'estatisticas_hemoprod_anual'...")
        conexao = self.conectar()
        cursor = conexao.cursor()

        sql = """
            INSERT INTO estatisticas_hemoprod_anual (
                ano, estado, unidade_federativa, natureza, 
                total_candidatos, total_aptos, total_inaptos, total_coletas, taxa_inaptidao
            ) VALUES %s;
        """

        tuplas = []
        for row in df.itertuples(index=False):
            tuplas.append((
                int(row.ano),
                str(row.estado),
                str(row.unidade_federativa),
                str(row.natureza),
                int(row.total_candidatos),
                int(row.total_aptos),
                int(row.total_inaptos),
                int(row.total_coletas),
                float(row.taxa_inaptidao)
            ))

        try:
            # Opcional: limpar dados antigos do ano para evitar duplicidade na carga total
            cursor.execute("DELETE FROM estatisticas_hemoprod_anual WHERE ano = 2021;")
            execute_values(cursor, sql, tuplas, page_size=5000)
            conexao.commit()
            print("[LOAD] Carga de Hemoprod concluída com sucesso no PostgreSQL!")
        except Exception as e:
            conexao.rollback()
            print(f"[ERROR] Erro ao carregar Hemoprod no banco: {e}")
        finally:
            cursor.close()
            conexao.close()