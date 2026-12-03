import pandas as pd
import numpy as np

np.random.seed(42)

n = 500  # tamanho da amostra

dados = {
    "idade": np.random.randint(18, 70, n),
    "sexo": np.random.choice(["M", "F"], n),
    "altura_cm": np.random.normal(170, 10, n).round(1),
    "peso_kg": np.random.normal(75, 15, n).round(1),
    "nivel_atividade": np.random.choice(
        ["Sedentário", "Moderado", "Ativo"], n, p=[0.4, 0.4, 0.2]
    ),
    "renda": np.random.normal(3500, 1500, n).round(2),
    "fumante": np.random.choice(["Sim", "Não"], n, p=[0.2, 0.8])
}

df = pd.DataFrame(dados)

# cálculo do IMC
df["imc"] = df["peso_kg"] / ((df["altura_cm"] / 100) ** 2)
df["imc"] = df["imc"].round(2)

# inserir valores ausentes propositalmente
for col in ["renda", "peso_kg"]:
    df.loc[df.sample(frac=0.05).index, col] = np.nan

df.to_csv("data/raw/dados.csv", index=False)

print("✅ dados.csv gerado com sucesso")
