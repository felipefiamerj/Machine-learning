def imputar_valores(df):
    df["populacao"] = df.groupby("uf")["populacao"].transform(
        lambda x: x.fillna(x.median())
    )
    df["homicidias"] = df.groupby("uf")["homicidios"].transform(
        lambda x: x.fillna(x.mean())
    )
    return df

#📌 Isso é decisão estatística justificável em banca e entrevista.