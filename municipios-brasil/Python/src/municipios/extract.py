import requests
import pandas as pd

from municipios.config import IBGE_API_URL

def extract_municipalities():
    response = requests.get(IBGE_API_URL, timeout=30)
    response.raise_for_status()
    data = response.json()

    municipalities = []

    for item in data:
        regiao_intermediaria = item.get("regiao-intermediaria")

        if not regiao_intermediaria:
            raise ValueError(f"Região intermediária ausente: {item['nome']}")

        uf = regiao_intermediaria.get("UF")

        if not uf:
            raise ValueError(f"UF não encontrada: {item['nome']}")

        regiao = uf.get("regiao")

        if not regiao:
            raise ValueError(f"Região não encontrada: {item['nome']}")

        municipalities.append({
            "cod_municipio": str(item["id"]),
            "nome_municipio": item["nome"],
            "cod_estado": str(uf["id"]),
            "sigla_estado": uf["sigla"],
            "nome_estado": uf["nome"],
            "cod_regiao": str(regiao["id"]),
            "nome_regiao": regiao["nome"]
        })

    return pd.DataFrame(municipalities)

if __name__ == "__main__":
    df = extract_municipalities()
    print(df.head())
    print(f"\nTotal de municípios: {len(df)}")

