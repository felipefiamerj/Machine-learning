# Unidade 2 — ajuste de hiperparâmetros de uma MLP
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.dados import RAIZ, carregar_titanic

NUMERICAS = ["pclass", "age", "sibsp", "parch", "fare"]
CATEGORICAS = ["sex", "embarked"]


def main() -> None:
    dados = carregar_titanic().dropna(subset=["survived"]).copy()
    X = dados[NUMERICAS + CATEGORICAS]
    y = dados["survived"].astype(int)
    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    num = Pipeline([
        ("imputar", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ])
    cat = Pipeline([
        ("imputar", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preparar = ColumnTransformer([
        ("num", num, NUMERICAS), ("cat", cat, CATEGORICAS)
    ], sparse_threshold=0.0)
    pipeline = Pipeline([
        ("preparar", preparar),
        ("rede", MLPClassifier(
            random_state=42, early_stopping=True, max_iter=1500
        )),
    ])

    busca = GridSearchCV(
        pipeline,
        param_grid={
            "rede__hidden_layer_sizes": [(8,), (16,), (16, 8), (32, 16)],
            "rede__alpha": [0.0001, 0.001, 0.01],
        },
        scoring={"recall": "recall", "roc_auc": "roc_auc", "f1": "f1"},
        refit="recall",
        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
        n_jobs=1,
    )
    busca.fit(X_treino, y_treino)

    previsao = busca.predict(X_teste)
    probabilidade = busca.predict_proba(X_teste)[:, 1]
    print("Melhor configuração pela média de recall na validação:")
    print(busca.best_params_)
    print(f"Recall médio na validação: {busca.best_score_:.3f}")
    print(f"AUC no teste reservado: {roc_auc_score(y_teste, probabilidade):.3f}")
    print(classification_report(
        y_teste, previsao, labels=[0, 1],
        target_names=["Não sobreviveu", "Sobreviveu"],
        digits=3, zero_division=0,
    ))

    pasta = RAIZ / "artefatos"
    pasta.mkdir(parents=True, exist_ok=True)
    arquivo = pasta / "modelo_titanic_mlp_ajustado.joblib"
    joblib.dump(busca.best_estimator_, arquivo)
    print(f"MLP ajustada salva em: {arquivo}")


if __name__ == "__main__":
    main()
