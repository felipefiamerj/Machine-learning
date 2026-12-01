# Unidade 1 — pré-processar dados sem aprender com o conjunto de teste
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.dados import carregar_titanic


NUMERICAS = ["pclass", "age", "sibsp", "parch", "fare"]
CATEGORICAS = ["sex", "embarked"]


def main() -> None:
    dados = carregar_titanic().dropna(subset=["survived"]).copy()
    X = dados[NUMERICAS + CATEGORICAS]
    y = dados["survived"].astype(int)

    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Ausentes no treino antes do tratamento:")
    print(X_treino.isna().sum())
    print(f"\nTamanho de treino: {len(X_treino)} | teste: {len(X_teste)}")
    print(f"Proporção de sobreviventes no treino: {y_treino.mean():.1%}")
    print(f"Proporção de sobreviventes no teste: {y_teste.mean():.1%}")

    numerico = Pipeline([
        ("preencher", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ])
    categoria = Pipeline([
        ("preencher", SimpleImputer(strategy="most_frequent")),
        ("codificar", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preparador = ColumnTransformer([
        ("numerico", numerico, NUMERICAS),
        ("categorico", categoria, CATEGORICAS),
    ], sparse_threshold=0.0)

    # fit_transform aprende medianas, escala e categorias apenas no treino.
    treino_pronto = preparador.fit_transform(X_treino)
    # O teste recebe as mesmas regras; não participa do aprendizado delas.
    teste_pronto = preparador.transform(X_teste)

    print("\nDados prontos para um algoritmo:")
    print(f"Formato do treino transformado: {treino_pronto.shape}")
    print(f"Formato do teste transformado: {teste_pronto.shape}")
    print(f"Há valores ausentes no treino transformado? {pd.isna(treino_pronto).any()}")
    print("\nEntradas X e respostas y permanecem separadas.")
    print("Não usamos 'alive': essa coluna revela a resposta 'survived'.")


if __name__ == "__main__":
    main()
