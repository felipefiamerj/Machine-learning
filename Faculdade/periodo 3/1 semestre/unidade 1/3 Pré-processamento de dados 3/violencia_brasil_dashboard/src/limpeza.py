import pandas as pd
import numpy as np

def limpar_dados(df):
    df["homicidios"] = pd.to_numeric(df["homicidios"], errors="coerce")
    df.loc[df["homicidios"] < 0, "homicidios"] = np.nan
    df["populacao"] = pd.to_numeric(df["populacao"], errors="coerce")
    return df



#########################################################################################################################
#👉 Aqui você:

#converte tipos

#elimina ruído

#cria NaN conscientemente
#Isso é engenharia de dados