import pandas as pd
from sqlalchemy import create_engine, text

from municipios.config import DATABASE_URL

EXPECTED_COLUMNS = [
    "cod_municipio",
    "nome_municipio",
    "cod_estado",
    "sigla_estado",
    "nome_estado",
    "cod_regiao",
    "nome_regiao"
]

def load_municipalities(df):
    if df.empty:
        raise ValueError("O DataFrame está vazio.")

    missing_columns = [column for column in EXPECTED_COLUMNS if column not in df.columns]

    if missing_columns:
        raise ValueError(f"Colunas ausentes: {missing_columns}")

    if df["cod_municipio"].duplicated().any():
        raise ValueError("Existem códigos municipais duplicados.")

    df = df[EXPECTED_COLUMNS].copy()

    df = df.astype(object).where(pd.notna(df), None)

    insert_query = text("""
        INSERT INTO municipio (
            cod_municipio,
            nome_municipio,
            cod_estado,
            sigla_estado,
            nome_estado,
            cod_regiao,
            nome_regiao
        )
        VALUES (
            :cod_municipio,
            :nome_municipio,
            :cod_estado,
            :sigla_estado,
            :nome_estado,
            :cod_regiao,
            :nome_regiao
        )
        ON CONFLICT (cod_municipio)
        DO UPDATE SET
            nome_municipio = EXCLUDED.nome_municipio,
            cod_estado = EXCLUDED.cod_estado,
            sigla_estado = EXCLUDED.sigla_estado,
            nome_estado = EXCLUDED.nome_estado,
            cod_regiao = EXCLUDED.cod_regiao,
            nome_regiao = EXCLUDED.nome_regiao;
    """)

    records = df.to_dict(orient="records")

    engine = create_engine(DATABASE_URL)

    try:
        with engine.begin() as connection:
            connection.execute(insert_query, records)

        print(f"{len(records)} municípios processados com sucesso.")

        return len(records)

    finally:
        engine.dispose()
