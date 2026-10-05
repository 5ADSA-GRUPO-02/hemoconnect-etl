import pandas as pd
from sqlalchemy import create_engine, text
from config import DATABASE_URL

def get_engine():
    return create_engine(DATABASE_URL)

def load_insert(df: pd.DataFrame, table_name: str) -> bool:
    """
    Realiza a inserção de novos registros tratados na tabela do PostgreSQL.
    """
    if df.empty:
        print("Nenhum dado para carregar no banco.")
        return False

    try:
        engine = get_engine()
        print(f"Inserindo {len(df)} registros na tabela '{table_name}'...")
        df.to_sql(name=table_name, con=engine, if_exists="append", index=False)
        print(f"Carga concluída com sucesso na tabela '{table_name}'!")
        return True
    except Exception as e:
        print(f"Erro ao inserir dados no PostgreSQL: {e}")
        return False

def load_upsert(df: pd.DataFrame, table_name: str, primary_key: str = "id") -> bool:
    """
    Realiza o salvar ou atualizar (UPSERT) na tabela do PostgreSQL.
    Se a chave primária existir, atualiza as colunas; se não existir, insere um novo registro.
    """
    if df.empty:
        print("Nenhum dado para salvar ou atualizar no banco.")
        return False

    try:
        engine = get_engine()
        columns = list(df.columns)
        update_columns = [col for col in columns if col != primary_key]

        cols_str = ", ".join(columns)
        vals_str = ", ".join([f":{col}" for col in columns])
        update_str = ", ".join([f"{col} = EXCLUDED.{col}" for col in update_columns])

        query = text(f"""
            INSERT INTO {table_name} ({cols_str})
            VALUES ({vals_str})
            ON CONFLICT ({primary_key})
            DO UPDATE SET {update_str};
        """)

        records = df.to_dict(orient="records")
        with engine.connect() as conn:
            with conn.begin():
                for row in records:
                    conn.execute(query, row)

        print(f"Sucesso: {len(records)} registros salvos/atualizados na tabela '{table_name}'.")
        return True
    except Exception as e:
        print(f"Erro ao salvar/atualizar dados no PostgreSQL: {e}")
        return False
