import os
from dotenv import load_dotenv

load_dotenv()

# Variáveis do PostgreSQL lidas do .env
POSTGRES_USER = os.getenv("POSTGRES_USER", "hemo")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "connect")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_DB = os.getenv("POSTGRES_DB", "hemoconnect")

# String de Conexão com o PostgreSQL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

# Diretórios de Entrada (Raw) e Saída (Processed) de Arquivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_RAW_DIR = os.path.join(BASE_DIR, "dados-brutos")
DATA_PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")

os.makedirs(DATA_RAW_DIR, exist_ok=True)
os.makedirs(DATA_PROCESSED_DIR, exist_ok=True)
