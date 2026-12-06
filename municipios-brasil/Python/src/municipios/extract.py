import requests
import pandas as pd

from municipios.config import IBGE_API_URL

def extract_municipalities():
    response = requests.get(IBGE_API_URL, timeout=30)
    response.raise_for_status()
    data = response.json()

    municipalities = []

    for item in data:
        uf = item["microrregiao"]["mesorregiao"]["UF"]
        regiao = uf["regiao"]

        municipalities.append({
            "cod_municipio": item["id"],
            "nome_municipio": item["nome"],
            "cod_estado": uf["id"],
            "sigla_estado": uf["sigla"],
            "nome_estado": uf["nome"],
            "cod_regiao": regiao["id"],
            "nome_regiao": regiao["nome"]
        })

    return pd.DataFrame(municipalities)

if __name__ == "__main__":
    df = extract_municipalities()
    print(df.head())
    print(f"\nTotal de municípios: {len(df)}")
