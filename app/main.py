import sys
import os

# Adiciona o diretório etl ao PATH de importação
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from extract.extractor import extract_from_csv
from transform.transformer import clean_doadores_data
from load.loader import load_upsert, load_insert

def run_etl_pipeline():
    """
    Orquestrador principal do Pipeline ETL:
    1. Extract (Extrai do arquivo local CSV/JSON)
    2. Transform (Limpa e trata os dados)
    3. Load (Salva ou atualiza no PostgreSQL)
    """
    print("=========================================")
    print("Iniciando Pipeline ETL HemoConnect")
    print("=========================================")

    # 1. EXTRACT: Leitura de arquivos locais brutos
    raw_df = extract_from_csv("doadores_raw.csv")

    if raw_df.empty:
        print("Dica: Adicione um arquivo 'doadores_raw.csv' dentro da pasta 'etl/data/raw/' para rodar a carga real.")
        print("=========================================")
        return

    # 2. TRANSFORM: Tratamento e sanitização dos dados
    transformed_df = clean_doadores_data(raw_df)

    # 3. LOAD: Salva ou Atualiza (UPSERT) na tabela do banco
    # Se a chave primária existir, atualiza; senão, insere.
    load_upsert(transformed_df, table_name="user_doador", primary_key="id")

    print("=========================================")
    print("Pipeline ETL finalizado com sucesso!")
    print("=========================================")

if __name__ == "__main__":
    run_etl_pipeline()
