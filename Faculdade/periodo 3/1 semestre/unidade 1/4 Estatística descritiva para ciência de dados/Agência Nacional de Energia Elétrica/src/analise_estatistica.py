import pandas as pd
import numpy as np


def calcular_estatisticas(df: pd.DataFrame) -> pd.DataFrame:
    resultados = {}

    for coluna in df.columns:
        serie = pd.to_numeric(df[coluna], errors="coerce").dropna()

        media = serie.mean()
        moda = serie.mode().iloc[0] if not serie.mode().empty else np.nan
        mediana = serie.median()
        q1 = serie.quantile(0.25)
        q3 = serie.quantile(0.75)
        amplitude = serie.max() - serie.min()
        variancia = serie.var(ddof=1)
        desvio_padrao = serie.std(ddof=1)
        coef_var = (desvio_padrao / media) * 100 if media != 0 else np.nan
        tempo_desligado = (serie == 0).sum()

        resultados[coluna] = {
            "Média": media,
            "Moda": moda,
            "Mediana": mediana,
            "Q1": q1,
            "Q3": q3,
            "Amplitude": amplitude,
            "Variância": variancia,
            "Desvio Padrão": desvio_padrao,
            "Coef. de Variação (%)": coef_var,
            "Tempo desligado (min)": tempo_desligado
        }

    return pd.DataFrame(resultados)
