from config import DATA_RAW_DIR
from extract.extractor import HemoconnectExtractor
from transform.transformer import HemoconnectTransformer
from load.loader import HemoconnectLoader

def executar_pipeline_completo():
    print("=== INICIANDO PIPELINE ETL HEMOCONNECT ===")
    
    extractor = HemoconnectExtractor(data_dir=DATA_RAW_DIR)
    transformer = HemoconnectTransformer()
    loader = HemoconnectLoader()
    
    try:
        # 1. Pipeline CNES (Estabelecimentos)
        df_raw_cnes = extractor.extrair_cnes(nome_arquivo="cnes_estabelecimentos.csv")
        df_transformed_cnes = transformer.transformar_cnes_para_hemocentros(df_raw_cnes)
        loader.carregar_hemocentros(df_transformed_cnes)
        
        # 2. Pipeline Hemoprod 2021 (Estatísticas Anuais)
        df_raw_hemoprod = extractor.extrair_hemoprod(nome_arquivo="BD Hemoprod 2021 - SAT.xlsx")
        df_transformed_hemoprod = transformer.transformar_hemoprod(df_raw_hemoprod)
        loader.carregar_hemoprod(df_transformed_hemoprod)
        
        print("=== PIPELINE COMPLETO EXECUTADO COM SUCESSO ===")
    except Exception as e:
        print(f"[ERRO NO PIPELINE]: {e}")

if __name__ == "__main__":
    executar_pipeline_completo()