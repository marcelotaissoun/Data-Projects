import pandas as pd
from sqlalchemy import create_engine, text

from municipios.config import DATABASE_URL

def load_municipalities(df):
# Ordem de carregamento: 1. Regiões 2. Estados 3. Municípios

    if df.empty:
        raise ValueError("O DataFrame está vazio.")

    required_columns = [
        "cod_municipio",
        "nome_municipio",
        "cod_estado",
        "sigla_estado",
        "nome_estado",
        "cod_regiao",
        "nome_regiao"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Colunas ausentes: {missing}")

    if df["cod_municipio"].duplicated().any():
        raise ValueError("Existem códigos municipais duplicados.")

    df = df[required_columns].copy()
    df = df.astype(object).where(pd.notna(df), None)

    engine = create_engine(DATABASE_URL)

    try:
        with engine.begin() as connection:
            regions = (df[["cod_regiao", "nome_regiao"]].drop_duplicates().to_dict(orient="records"))

            connection.execute(
                text("""
                    INSERT INTO regiao (cod_regiao, nome_regiao)
                    VALUES (:cod_regiao, :nome_regiao)
                    ON CONFLICT (cod_regiao)
                    DO UPDATE SET
                        nome_regiao = EXCLUDED.nome_regiao;
                """),
                regions
            )

            states = (df[["cod_estado", "sigla_estado", "nome_estado", "cod_regiao"]].drop_duplicates(subset=["cod_estado"]).to_dict(orient="records"))

            connection.execute(
                text("""
                    INSERT INTO estado (cod_estado, sigla_estado, nome_estado, cod_regiao)
                    VALUES (:cod_estado, :sigla_estado, :nome_estado, :cod_regiao)
                    ON CONFLICT (cod_estado)
                    DO UPDATE SET
                        sigla_estado = EXCLUDED.sigla_estado,
                        nome_estado = EXCLUDED.nome_estado,
                        cod_regiao = EXCLUDED.cod_regiao;
                """),
                states
            )

            municipalities = (df[["cod_municipio", "nome_municipio", "cod_estado"]].to_dict(orient="records"))

            connection.execute(
                text("""
                    INSERT INTO municipio (cod_municipio, nome_municipio, cod_estado)
                    VALUES (:cod_municipio, :nome_municipio, :cod_estado)
                    ON CONFLICT (cod_municipio)
                    DO UPDATE SET
                        nome_municipio = EXCLUDED.nome_municipio,
                        cod_estado = EXCLUDED.cod_estado;
                """),
                municipalities
            )

        print(f"Regiões processadas: {len(regions)}")
        print(f"Estados processados: {len(states)}")
        print(f"Municípios processados: {len(municipalities)}")
        return len(municipalities)

    finally:
        engine.dispose()
