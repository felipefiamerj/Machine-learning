import pandas as pd

def carregar_e_limpar_dados():
    df = pd.read_csv("data/consumo_residencial.csv")

    df["consumo_kwh_mensal"] = df["consumo_kwh_mensal"].astype(float)
    df["moradores"] = df["moradores"].astype(int)

    return df