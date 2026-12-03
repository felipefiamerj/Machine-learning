import random
import pandas as pd

def gerar_dados(qtd_residencias=500):
    dados = []

    for i in range(qtd_residencias):
        consumo_kwh = round(random.uniform(80, 450), 2)
        moradores = random.randint(1, 6)
        cidade = random.choice(["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador", "Curitiba"])

        dados.append({
            "id_residencia": i + 1,
            "cidade": cidade,
            "moradores": moradores,
            "consumo_kwh_mensal": consumo_kwh
        })

    df = pd.DataFrame(dados)
    df.to_csv("data/consumo_residencial.csv", index=False)
    print("✅ Dataset gerado com sucesso!")

    return df
