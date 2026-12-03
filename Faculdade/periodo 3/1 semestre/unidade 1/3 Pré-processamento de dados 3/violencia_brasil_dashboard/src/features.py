import pandas as pd

def criar_features(df):
    df["taxa_100k"] = (df["homicidios"] / df["populacao"]) * 100000

    df["nivel_violencia"] = pd.cut(
        df["taxa_100k"],
        bins=[0, 20, 40, 1000],
        labels=["BAIXA","MEDIA","ALTA"]
    )

    return df
