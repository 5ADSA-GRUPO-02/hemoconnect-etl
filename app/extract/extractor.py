import pandas as pd
import os

class HemoconnectExtractor:
    def __init__(self, data_dir="./dados_brutos"):
        self.data_dir = data_dir

    def extrair_cnes(self, nome_arquivo="cnes_estabelecimentos.csv"):
        caminho = os.path.join(self.data_dir, nome_arquivo)
        print(f"[EXTRACT] Lendo arquivo CNES de: {caminho}")
        # Lendo com o separador correto e codificação padrão de bases do SUS
        df = pd.read_csv(caminho, sep=';', encoding='latin1', low_memory=False)
        return df

    def extrair_hemoprod(self, nome_arquivo="BD Hemoprod 2021 - SAT.xlsx"):
        caminho = os.path.join(self.data_dir, nome_arquivo)
        print(f"[EXTRACT] Lendo arquivo Hemoprod de: {caminho}")
        df = pd.read_excel(caminho, sheet_name='Hemoprod2021')
        return df