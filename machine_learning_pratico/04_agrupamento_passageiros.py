import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

from src.dados import carregar_titanic


COLUNAS_PARA_AGRUPAR = ["pclass", "age", "sibsp", "parch", "fare"]


def main() -> None:
    dados = carregar_titanic().dropna(subset=["survived"]).copy()
    X_bruto = dados[COLUNAS_PARA_AGRUPAR]

    # O alvo NÃO entra no agrupamento.
    X_sem_faltantes = SimpleImputer(strategy="median").fit_transform(X_bruto)
    X = StandardScaler().fit_transform(X_sem_faltantes)

    ks = range(2, 9)
    inercias = []
    silhuetas = []

    for k in ks:
        modelo = KMeans(n_clusters=k, random_state=42, n_init=20)
        grupos = modelo.fit_predict(X)
        inercias.append(modelo.inertia_)
        silhuetas.append(silhouette_score(X, grupos))

    resultados = pd.DataFrame(
        {"k": list(ks), "inercia": inercias, "silhueta": silhuetas}
    )
    print("=== Comparação exploratória de k ===")
    print(resultados.round(3).to_string(index=False))

    melhor_k = int(resultados.loc[resultados["silhueta"].idxmax(), "k"])
    print(
        f"\nMaior silhueta entre os valores experimentados: k={melhor_k}. "
        "Isso é uma pista para investigar, não uma verdade automática."
    )

    modelo_final = KMeans(
        n_clusters=melhor_k,
        random_state=42,
        n_init=20,
    )
    dados["cluster"] = modelo_final.fit_predict(X)

    # survived é examinada só depois, para descrever os grupos.
    perfil = dados.groupby("cluster").agg(
        quantidade=("cluster", "size"),
        idade_media=("age", "mean"),
        tarifa_mediana=("fare", "median"),
        classe_mais_comum=("pclass", lambda s: s.mode().iloc[0]),
        fracao_sobreviventes=("survived", "mean"),
    )
    print("\n=== Perfil descritivo dos grupos ===")
    print(perfil.round(3))

    fig, eixos = plt.subplots(1, 2, figsize=(11, 4))
    eixos[0].plot(resultados["k"], resultados["inercia"], marker="o")
    eixos[0].set_title("Método do cotovelo")
    eixos[0].set_xlabel("Número de grupos (k)")
    eixos[0].set_ylabel("Inércia")

    eixos[1].plot(resultados["k"], resultados["silhueta"], marker="o")
    eixos[1].set_title("Pontuação de silhueta")
    eixos[1].set_xlabel("Número de grupos (k)")
    eixos[1].set_ylabel("Silhueta")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
