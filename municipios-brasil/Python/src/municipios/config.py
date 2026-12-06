import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import URL

# Caminho da raiz do projeto municipios-brasil
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Carrega as variáveis do arquivo .env
load_dotenv(PROJECT_ROOT / ".env")

# Configurações do PostgreSQL
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "municipios_brasil")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

# URL de conexão com o banco de dados
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

# API de localidades do IBGE
IBGE_API_URL = (
    "https://servicodados.ibge.gov.br/api/v1/"
    "localidades/municipios"
)
