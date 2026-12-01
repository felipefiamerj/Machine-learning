# Unidade 4 — ROC/AUC e escolha do limiar usando validação
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    RocCurveDisplay,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.dados import carregar_titanic

NUMERICAS = ["pclass", "age", "sibsp", "parch", "fare"]
CATEGORICAS = ["sex", "embarked"]


def main() -> None:
    dados = carregar_titanic().dropna(subset=["survived"]).copy()
    X = dados[NUMERICAS + CATEGORICAS]
    y = dados["survived"].astype(int)

    # Primeiro separamos o teste; depois dividimos o restante em treino/validação.
    X_dev, X_teste, y_dev, y_teste = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    X_treino, X_validacao, y_treino, y_validacao = train_test_split(
        X_dev, y_dev, test_size=0.25, random_state=42, stratify=y_dev
    )

    numerico = Pipeline([
        ("imputar", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ])
    categorico = Pipeline([
        ("imputar", SimpleImputer(strategy="most_frequent")),
        ("codificar", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preparar = ColumnTransformer([
        ("num", numerico, NUMERICAS),
        ("cat", categorico, CATEGORICAS),
    ], sparse_threshold=0.0)
    modelo = Pipeline([
        ("preparar", preparar),
        ("knn", KNeighborsClassifier(n_neighbors=5, weights="distance")),
    ])
    modelo.fit(X_treino, y_treino)

    # O limiar é escolhido na validação, sem consultar o teste.
    prob_validacao = modelo.predict_proba(X_validacao)[:, 1]
    limiares = np.arange(0.20, 0.81, 0.01)
    f1_validacao = [
        f1_score(y_validacao, prob_validacao >= t, zero_division=0)
        for t in limiares
    ]
    limiar_escolhido = float(limiares[int(np.argmax(f1_validacao))])

    prob_teste = modelo.predict_proba(X_teste)[:, 1]
    previsao_padrao = (prob_teste >= 0.50).astype(int)
    previsao_ajustada = (prob_teste >= limiar_escolhido).astype(int)

    print(f"Limiar escolhido na validação: {limiar_escolhido:.2f}")
    print(f"F1 máximo na validação: {max(f1_validacao):.3f}")
    print(f"AUC no teste (independente do limiar): {roc_auc_score(y_teste, prob_teste):.3f}")
    print("\nTeste com limiar padrão 0,50:")
    print(f"Precisão={precision_score(y_teste, previsao_padrao):.3f}; "
          f"Recall={recall_score(y_teste, previsao_padrao):.3f}; "
          f"F1={f1_score(y_teste, previsao_padrao):.3f}")
    print("Teste com limiar escolhido na validação:")
    print(f"Precisão={precision_score(y_teste, previsao_ajustada):.3f}; "
          f"Recall={recall_score(y_teste, previsao_ajustada):.3f}; "
          f"F1={f1_score(y_teste, previsao_ajustada):.3f}")

    ConfusionMatrixDisplay.from_predictions(
        y_teste, previsao_ajustada,
        display_labels=["Não sobreviveu", "Sobreviveu"], cmap="Blues"
    )
    plt.title(f"Teste reservado — limiar {limiar_escolhido:.2f}")
    plt.tight_layout()
    plt.show()
    RocCurveDisplay.from_predictions(y_teste, prob_teste)
    plt.title("Curva ROC no teste reservado")
    plt.tight_layout()
    plt.show()

    print("\nO teste foi consultado só depois da escolha do limiar.")
    print("AUC avalia ordenação das probabilidades; não depende de um limiar único.")


if __name__ == "__main__":
    main()
