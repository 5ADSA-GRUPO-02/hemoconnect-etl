import os
import json
import pandas as pd
from config import DATA_RAW_DIR

def extract_from_csv(file_name: str) -> pd.DataFrame:
    """
    Extrai dados de um arquivo CSV localizado na pasta etl/data/raw/.
    """
    file_path = os.path.join(DATA_RAW_DIR, file_name)
    if not os.path.exists(file_path):
        print(f"Arquivo {file_name} não encontrado em {DATA_RAW_DIR}.")
        return pd.DataFrame()
    
    print(f"Lendo arquivo CSV: {file_path}")
    return pd.read_csv(file_path)

def extract_from_json(file_name: str) -> list:
    """
    Extrai dados de um arquivo JSON localizado na pasta etl/data/raw/.
    """
    file_path = os.path.join(DATA_RAW_DIR, file_name)
    if not os.path.exists(file_path):
        print(f"Arquivo {file_name} não encontrado em {DATA_RAW_DIR}.")
        return []

    print(f"Lendo arquivo JSON: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)
