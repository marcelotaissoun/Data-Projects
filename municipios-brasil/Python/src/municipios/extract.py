import requests
import pandas as pd

from municipios.config import IBGE_API_URL

BASE_URL = "https://servicodados.ibge.gov.br/api/v1/localidades"

def extract_municipalities():
    # 1. Extrair municípios
    response = requests.get(IBGE_API_URL, timeout=30)
    response.raise_for_status()
    municipalities_data = response.json()

    # 2. Extrair estados
    response_states = requests.get(f"{BASE_URL}/estados", timeout=30)
    response_states.raise_for_status()
    states_data = response_states.json()

    # 3. Criar dicionário de estados
    states = {}
    for state in states_data:
        region = state["regiao"]

        states[str(state["id"])] = {
            "cod_estado": str(state["id"]),
            "sigla_estado": state["sigla"],
            "nome_estado": state["nome"],
            "cod_regiao": str(region["id"]),
            "nome_regiao": region["nome"]
        }

    # 4. Associar municípios aos estados
    municipalities = []
    for item in municipalities_data:
        municipality_code = str(item["id"])

        # Os dois primeiros dígitos identificam a UF
        state_code = municipality_code[:2]
        state = states.get(state_code)

        if state is None:
            raise ValueError(
                f"Estado não encontrado para o município: "
                f"{item['nome']} ({municipality_code})"
            )

        municipalities.append({"cod_municipio": municipality_code, "nome_municipio": item["nome"], **state})

    return pd.DataFrame(municipalities)

if __name__ == "__main__":
    df = extract_municipalities()
    print(df.head())
    print(f"\nTotal de municípios: {len(df)}")
