import pandas as pd

def transform_municipalities(df):

    if df.empty:
        raise ValueError("O DataFrame está vazio.")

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

    valid_codes = (
        df["cod_municipio"].str.fullmatch(r"\d{7}", na=False))

    if not valid_codes.all():
        raise ValueError("Existem códigos municipais inválidos.")

    required_columns = [
        "cod_municipio",
        "nome_municipio",
        "cod_estado",
        "sigla_estado",
        "nome_estado",
        "cod_regiao",
        "nome_regiao"
    ]

    if df[required_columns].isna().any().any():
        raise ValueError("Existem campos obrigatórios sem preenchimento.")

    df = df.drop_duplicates(subset=["cod_municipio"])

    df = df.sort_values(by=["nome_estado", "nome_municipio"])

    return df.reset_index(drop=True)
