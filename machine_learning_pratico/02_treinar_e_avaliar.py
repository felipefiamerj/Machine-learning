import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    RocCurveDisplay,
    classification_report,
    roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.dados import RAIZ, carregar_titanic


PREVISORES_NUMERICOS = ["pclass", "age", "sibsp", "parch", "fare"]
PREVISORES_CATEGORICOS = ["sex", "embarked"]
ALVO = "survived"


def criar_preprocessador() -> ColumnTransformer:
    numerico = Pipeline(
        steps=[
            ("imputar_mediana", SimpleImputer(strategy="median")),
            ("padronizar", StandardScaler()),
        ]
    )
    categorico = Pipeline(
        steps=[
            ("imputar_categoria", SimpleImputer(strategy="most_frequent")),
            (
                "codificar",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
            ),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("num", numerico, PREVISORES_NUMERICOS),
            ("cat", categorico, PREVISORES_CATEGORICOS),
        ],
        sparse_threshold=0.0,
    )


def main() -> None:
    dados = carregar_titanic().dropna(subset=[ALVO]).copy()
    X = dados[PREVISORES_NUMERICOS + PREVISORES_CATEGORICOS]
    y = dados[ALVO].astype(int)

    # O teste fica guardado até a avaliação final.
    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    pipeline = Pipeline(
        steps=[
            ("preparar", criar_preprocessador()),
            ("modelo", GaussianNB()),
        ]
    )

    # Dentro de cada dobra, a preparação aprende só do trecho de treino.
    possibilidades = [
        {"modelo": [GaussianNB()]},
        {
            "modelo": [KNeighborsClassifier()],
            "modelo__n_neighbors": [3, 5, 7, 9, 11],
            "modelo__weights": ["uniform", "distance"],
            "modelo__p": [1, 2],
        },
        {
            "modelo": [
                MLPClassifier(
                    random_state=42,
                    early_stopping=True,
                    max_iter=1200,
                )
            ],
            "modelo__hidden_layer_sizes": [(16,), (32,), (32, 16)],
            "modelo__alpha": [0.0001, 0.001, 0.01],
        },
    ]

    validacao = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )
    metricas = {
        "roc_auc": "roc_auc",
        "f1": "f1",
        "recall": "recall",
        "balanced_accuracy": "balanced_accuracy",
    }

    busca = GridSearchCV(
        estimator=pipeline,
        param_grid=possibilidades,
        scoring=metricas,
        refit="roc_auc",
        cv=validacao,
        n_jobs=1,
        return_train_score=False,
    )
    busca.fit(X_treino, y_treino)

    resultados = pd.DataFrame(busca.cv_results_)
    resultados["nome_modelo"] = [
        type(modelo).__name__ for modelo in resultados["param_modelo"]
    ]
    melhores_por_modelo = resultados.groupby("nome_modelo")[
        "mean_test_roc_auc"
    ].idxmax()
    comparacao = (
        resultados.loc[
            melhores_por_modelo,
            [
                "nome_modelo",
                "mean_test_roc_auc",
                "mean_test_f1",
                "mean_test_recall",
            ],
        ]
        .set_index("nome_modelo")
        .rename(
            columns={
                "mean_test_roc_auc": "auc_media",
                "mean_test_f1": "f1_media",
                "mean_test_recall": "recall_medio",
            }
        )
        .sort_values("auc_media", ascending=False)
    )

    print("\n=== Comparação na validação cruzada (treino) ===")
    print(comparacao.round(3))
    print("\n=== Melhor configuração segundo AUC médio ===")
    print(f"Modelo: {type(busca.best_estimator_.named_steps['modelo']).__name__}")
    print(f"AUC média de validação: {busca.best_score_:.3f}")
    print(f"Parâmetros: {busca.best_params_}")

    # Só agora avaliamos no conjunto que ficou separado.
    previsao = busca.predict(X_teste)
    probabilidade = busca.predict_proba(X_teste)[:, 1]
    auc_teste = roc_auc_score(y_teste, probabilidade)

    print("\n=== Resultado final no teste reservado ===")
    print(f"AUC: {auc_teste:.3f}")
    print(
        classification_report(
            y_teste,
            previsao,
            labels=[0, 1],
            target_names=["Não sobreviveu", "Sobreviveu"],
            zero_division=0,
            digits=3,
        )
    )

    ConfusionMatrixDisplay.from_predictions(
        y_teste,
        previsao,
        display_labels=["Não sobreviveu", "Sobreviveu"],
        cmap="Blues",
    )
    plt.title("Matriz de confusão — teste reservado")
    plt.tight_layout()
    plt.show()

    RocCurveDisplay.from_predictions(y_teste, probabilidade)
    plt.title("Curva ROC — teste reservado")
    plt.tight_layout()
    plt.show()

    pasta_modelos = RAIZ / "artefatos"
    pasta_modelos.mkdir(parents=True, exist_ok=True)
    arquivo_modelo = pasta_modelos / "modelo_titanic.joblib"
    joblib.dump(busca.best_estimator_, arquivo_modelo)
    print(f"\nPipeline completa salva em: {arquivo_modelo}")

    print(
        "\nRevisão: escolha o modelo pela validação; use o teste uma vez "
        "para estimar como ele pode se comportar em dados novos."
    )


if __name__ == "__main__":
    main()
