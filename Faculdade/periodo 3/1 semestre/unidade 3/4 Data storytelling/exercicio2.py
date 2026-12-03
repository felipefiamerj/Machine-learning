import pandas as pd

dados = {
    "mes": ["Janeiro", "Fevereiro", "Março", "Abril", "Maio"],
    "vendas":[12000, 15000, 17000, 14000, 20000]
}

df = pd.DataFrame(dados)

print("Dados de vendas")
print(df)

media = df["vendas"].mean()
print("\nMédia de vendas:")
print(media)