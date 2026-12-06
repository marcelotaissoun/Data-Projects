import argparse
from pathlib import Path

from municipios.extract import extract_municipalities
from municipios.transform import transform_municipalities
from municipios.load import load_municipalities

def run_pipeline(load_to_database=True, output_path=None):
    print("\nIniciando pipeline de municípios...\n")
    print("[1/3] Extraindo dados do IBGE...")

    df = extract_municipalities()

    print(f"Registros extraídos: {len(df)}")
    print("\n[2/3] Transformando os dados...")

    df = transform_municipalities(df)

    print(f"Registros após transformação: {len(df)}")

    if load_to_database:
        print("\n[3/3] Carregando dados no PostgreSQL...")
        load_municipalities(df)
    else:
        print("\n[3/3] Carregamento no PostgreSQL ignorado.")

    if output_path:
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        df.to_csv(output_file, index=False, encoding="utf-8-sig")

        print(f"\nArquivo CSV salvo em: {output_file}")
      
    print("\nPipeline finalizado!")
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pipeline ETL dos municípios brasileiros")

    parser.add_argument(
        "--no-load",
        action="store_true",
        help="Executa extração e transformação sem carregar no PostgreSQL."
    )

    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Caminho opcional para exportar os dados tratados em CSV."
    )

    args = parser.parse_args()

    run_pipeline(load_to_database=not args.no_load, output_path=args.output)
