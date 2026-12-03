import pandas as pd

def resumo_estatistico(df):
    return df.describe()

def distribuicao_variaveis(df):
    distribuicoes = {}
    for col in df.columns:
        distribuicoes[col] = df[col].value_counts()
    return distribuicoes

def correlacao(df):
    df_numerico = df.select_dtypes(include="number")
    return df_numerico.corr()
