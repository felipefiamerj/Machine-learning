import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "mes": ["Janeiro", "Fevereiro", "Março", "Abril", "Maio"],
    "vendas": [12000, 15000, 17000, 14000, 20000]
}

df = pd.DataFrame(dados)

plt.figure(figsize=(8, 5))

plt.plot(df["mes"], df["vendas"], marker="o", linestyle="-", color="b")

plt.title("Evolução das vendas")
plt.xlabel("Mês")
plt.ylabel("Vendas (R$)")
plt.show()