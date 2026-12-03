from eda.limpeza import (
    carregar_dados,
    tratar_valores_ausentes,
    tratar_outliers,
    normalizar_dados
)
from eda.analise import resumo_estatistico, correlacao
from eda.visualizacao import plot_histogramas, plot_correlacao

# Caminha dos dados

CAMINHO_DADOS = "data/raw/dados.csv"

#pipeline AED
df = carregar_dados(CAMINHO_DADOS)
df = tratar_valores_ausentes(df)
df = tratar_outliers(df)
df = normalizar_dados(df)

print("Resumo estatistico")
print(resumo_estatistico(df))

print("\nCorrelacao:")
print(correlacao(df))

plot_histogramas(df)
plot_correlacao(df)

#salvar dados tratados
df.to_csv("data/processed/dados_tratados.csv", index=False)