import matplotlib.pyplot as plt

def gerar_boxplot(df, caminho):
    plt.figure(figsize=(10, 6))
    df.boxplot()
    plt.title("Distribuição do consumo por grupo (Boxplot)")
    plt.ylabel("Consumo de energia")
    plt.tight_layout()
    plt.savefig(caminho)
    plt.close()

def gerar_grafico_medias(estatisticas, caminho):
    medias = estatisticas.loc["Média"]

    plt.figure(figsize=(8, 5))
    medias.plot(kind="bar")
    plt.title("Média de consumo por grupo")
    plt.ylabel("Consumo médio")
    plt.xlabel("Grupos")
    plt.tight_layout()
    plt.savefig(caminho)
    plt.close()

def gerar_consumo_temporal(df, caminho):
    plt.figure(figsize=(12, 6))
    for col in df.columns:
        plt.plot(df[col].values, label=col, alpha=0.8)

    plt.title("Consumo de energia ao longo do tempo")
    plt.xlabel("Tempo (minutos)")
    plt.ylabel("Consumo")
    plt.legend()
    plt.tight_layout()
    plt.savefig(caminho)
    plt.close()
