import pandas as pd
import numpy as np

class HemoconnectTransformer:
    def transformar_cnes_para_hemocentros(self, df_cnes):
        print("[TRANSFORM] Limpando e transformando dados do CNES para a tabela 'hemocentros'...")
        
        df = df_cnes.copy()
        
        # Renomear colunas para bater com o esquema do banco
        df = df.rename(columns={
            'CO_CNES': 'cnes_codigo',
            'NO_FANTASIA': 'nome',
            'NO_RAZAO_SOCIAL': 'razao_social_temp',
            'DS_ESFERA_ADMINISTRATIVA': 'esfera_administrativa',
            'NO_BAIRRO': 'bairro',
            'CO_UF': 'estado'
        })
        
        # Se o nome fantasia for nulo, usa a razão social
        df['nome'] = df['nome'].fillna(df['razao_social_temp'])
        
        # Tratamento de coordenadas geográficas
        df['latitude'] = pd.to_numeric(df['NU_LATITUDE'], errors='coerce') / 10000.0
        df['longitude'] = pd.to_numeric(df['NU_LONGITUDE'], errors='coerce') / 10000.0
        
        # Conversão de flags para booleano
        df['possui_centro_cirurgico'] = df['ST_CENTRO_CIRURGICO'].fillna(0).astype(bool)
        df['atendimento_hospitalar'] = df['ST_ATEND_HOSPITALAR'].fillna(0).astype(bool)
        
        # Atribuição de valores padrão para campos obrigatórios do banco
        df['cnpj'] = '00.000.000/0001-' + df['cnes_codigo'].astype(str).str.zfill(2)
        df['email_institucional'] = 'contato_cnes_' + df['cnes_codigo'].astype(str) + '@hemoconnect.temp'
        df['responsavel'] = 'Gestor Responsável CNES'
        df['registro_institucional'] = 'REG-' + df['cnes_codigo'].astype(str)
        
        # Seleção de colunas finais compatíveis com o banco
        colunas_finais = [
            'cnes_codigo', 'nome', 'cnpj', 'email_institucional', 'responsavel', 
            'registro_institucional', 'bairro', 'estado', 'esfera_administrativa', 
            'possui_centro_cirurgico', 'atendimento_hospitalar', 'latitude', 'longitude'
        ]
        
        df_transformado = df[colunas_finais].dropna(subset=['cnes_codigo', 'nome'])
        print(f"[TRANSFORM] {len(df_transformado)} registros transformados com sucesso.")
        return df_transformado

    def transformar_hemoprod(self, df_hemoprod):
        print("[TRANSFORM] Limpando e transformando dados do Hemoprod...")
        df = df_hemoprod.copy()
        
        # Renomear colunas para o padrão do banco
        df = df.rename(columns={
            'Ano': 'ano',
            'UF': 'estado',
            'Unidade federativa': 'unidade_federativa',
            'Natureza': 'natureza',
            'Total Candidato a Doação': 'total_candidatos',
            'Total Aptos Clínicos': 'total_aptos',
            'Total Inaptos Clinicos': 'total_inaptos',
            'Total de Coletas': 'total_coletas'
        })
        
        # Garantir valores numéricos e tratar nulos
        colunas_numericas = ['ano', 'total_candidatos', 'total_aptos', 'total_inaptos', 'total_coletas']
        for col in colunas_numericas:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
            
        # Calcular taxa de inaptidão (%)
        df['taxa_inaptidao'] = np.where(
            df['total_candidatos'] > 0, 
            (df['total_inaptos'] / df['total_candidatos']) * 100, 
            0.0
        )
        
        colunas_finais = [
            'ano', 'estado', 'unidade_federativa', 'natureza', 
            'total_candidatos', 'total_aptos', 'total_inaptos', 'total_coletas', 'taxa_inaptidao'
        ]
        
        df_transformado = df[colunas_finais].dropna(subset=['estado', 'ano'])
        print(f"[TRANSFORM] {len(df_transformado)} registros de Hemoprod transformados com sucesso.")
        return df_transformado