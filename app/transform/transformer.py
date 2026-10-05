import pandas as pd

def clean_doadores_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Realiza a limpeza, normalização e validação dos dados de doadores.
    """
    if df.empty:
        return df

    # Remove linhas totalmente vazias
    df = df.dropna(how="all").copy()

    # Sanitização da coluna nome (remove espaços nas pontas e padroniza Capitalização)
    if "nome" in df.columns:
        df["nome"] = df["nome"].astype(str).str.strip().str.title()

    # Normalização de Tipo Sanguíneo (ex: 'o+' -> 'O+')
    if "tipo_sanguineo" in df.columns:
        df["tipo_sanguineo"] = df["tipo_sanguineo"].astype(str).str.strip().str.upper()

    print(f"Transformação concluída: {len(df)} registros processados.")
    return df
