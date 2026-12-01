# Unidade 2 — treinar uma rede neural MLP para classificação
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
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

    numerico = Pipeline([
        ("imputar", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ])
    categorico = Pipeline([
        ("imputar", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preparar = ColumnTransformer([
        ("num", numerico, NUMERICAS),
        ("cat", categorico, CATEGORICAS),
    ], sparse_threshold=0.0)

    rede = MLPClassifier(
        hidden_layer_sizes=(16, 8),
        activation="relu",
        alpha=0.001,
        max_iter=1500,
        early_stopping=True,
        random_state=42,
    )
    modelo = Pipeline([("preparar", preparar), ("rede", rede)])
    modelo.fit(X_treino, y_treino)

    previsao = modelo.predict(X_teste)
    probabilidades = modelo.predict_proba(X_teste)[:, 1]
    print("Camadas ocultas: 16 neurônios e 8 neurônios")
    print(f"Acurácia: {accuracy_score(y_teste, previsao):.3f}")
    print(f"AUC: {roc_auc_score(y_teste, probabilidades):.3f}")
    print(classification_report(
        y_teste, previsao, labels=[0, 1],
        target_names=["Não sobreviveu", "Sobreviveu"],
        digits=3, zero_division=0,
    ))

    pasta = RAIZ / "artefatos"
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / "modelo_titanic_mlp.joblib"
    joblib.dump(modelo, destino)
    print(f"MLP salva em: {destino}")


if __name__ == "__main__":
    main()
