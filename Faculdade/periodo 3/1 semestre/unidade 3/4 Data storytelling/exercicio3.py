import pandas as pd

dados = {
    "mes": ["Janeiro", "Fevereiro", "Março", "Abril", "Maio"],
    "vendas": [12000, 15000, 17000, 14000, 20000]
}

df = pd.DataFrame(dados)

melhor_mes = df.loc[df["vendas"].idxmax()]
pior_mes = df.loc[df["vendas"].idxmin()]

print("Narrativa baseada nos dados")
print("----------------------------------------")

print(f" O melhor Mês de vendas foi {melhor_mes['mes']} com {melhor_mes['vendas']} reais.")
print(f"O pior mÊs foi {pior_mes['mes']} com {pior_mes['vendas']} reais.")
