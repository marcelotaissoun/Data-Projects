import pandas as pd

def transform_municipalities(df):
    df = df.copy()
    df.columns = df.columns.str.lower().str.strip()

  code_columns = [
        "cod_municipio",
        "cod_estado",
        "cod_regiao"
    ]

    for column in code_columns:
        df[column] = (df[column].astype("string").str.strip())

    text_columns = [
        "nome_municipio",
        "sigla_estado",
        "nome_estado",
        "nome_regiao"
    ]

    for column in text_columns:
        df[column] = (df[column].astype("string").str.strip())

    valid_codes = (df["cod_municipio"].str.fullmatch(r"\d{7}", na=False))

    if not valid_codes.all():
        raise ValueError("Existem códigos municipais inválidos.")

    df = df.drop_duplicates(subset=["cod_municipio"])

    df = df.sort_values(by=["nome_estado", "nome_municipio"])

    return df.reset_index(drop=True)
