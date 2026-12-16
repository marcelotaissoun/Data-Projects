import argparse
from pathlib import Path

from municipios.config import PROJECT_ROOT
from municipios.extract import extract_municipalities
from municipios.transform import transform_municipalities
from municipios.load import load_municipalities

RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

def save_dataframe(df, directory, filename):
    directory.mkdir(parents=True, exist_ok=True)

    file_path = directory / filename

    df.to_csv(file_path, index=False, encoding="utf-8-sig")

    print(f"Arquivo salvo: {file_path}")
    return file_path

def run_pipeline(load_to_database=True):
    print("\nIniciando pipeline de municípios...\n")
    print("[1/3] Extraindo dados do IBGE...")

    df = extract_municipalities()
    print(f"Registros extraídos: {len(df)}")

    save_dataframe(df, RAW_DIR, "municipios_ibge.csv")

    print("\n[2/3] Transformando os dados...")
    
    df = transform_municipalities(df)
    print(f"Registros após transformação: {len(df)}")

    save_dataframe(df, PROCESSED_DIR, "municipios_tratados.csv")

    if load_to_database:
        print("\n[3/3] Carregando dados no PostgreSQL...")
        load_municipalities(df)
    else:
        print("\n[3/3] Carregamento no PostgreSQL ignorado.")

    print("\nPipeline finalizado!")
    return df

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pipeline ETL dos municípios brasileiros")

    parser.add_argument("--no-load", action="store_true", help="Executa sem carregar os dados no PostgreSQL.")

    args = parser.parse_args()

    run_pipeline(load_to_database=not args.no_load)
