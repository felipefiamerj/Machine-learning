from sklearn.linear_model import LinearRegression

def treinar_modelo(df):
    X = df[["moradores"]]
    y = df["consumo_kwh_mensal"]

    model = LinearRegression()
    model.fit(X, y)

    return model
