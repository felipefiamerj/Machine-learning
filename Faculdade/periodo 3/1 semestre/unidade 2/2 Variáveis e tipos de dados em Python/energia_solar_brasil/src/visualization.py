import matplotlib.pyplot as plt

def plotar_consumo(df):
    plt.hist(df["consumo_kwh_mensal"], bins=20)
    plt.title("Distribuição do consumo de Energia (KWH/mês)")
    plt.xlabel("Consumo (KWh)")
    plt.ylabel("Quantidade de residências")
    plt.show()