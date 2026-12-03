from src.config import PRECO_KWH, TAXA_REAJUSTE_ANUAL, ANOS_PROJECAO

def calcular_gastos(df):
    df["custo_mensal"] = df["consumo_kwh_mensal"] * PRECO_KWH
    df["custo_anual"] = df["custo_mensal"] * 12
    return df


def simular_energia_solar(df, economia_percentual=0.6):
    df["custo_com_solar"] = df["custo_mensal"] * (1 - economia_percentual)
    df["economia_mensal"] = df["custo_mensal"] - df["custo_com_solar"]
    return df
