# Unidade 3 — validação cruzada e métricas para kNN
import numpy as np
from sklearn.datasets import load_wine
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import cross_validate, train_test_split, StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main() -> None:
    vinho = load_wine(as_frame=True)
    X, y = vinho.data, vinho.target
    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    modelo = make_pipeline(
        StandardScaler(), KNeighborsClassifier(n_neighbors=5)
    )
    divisao = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    metricas = {
        "acuracia": "accuracy",
        "precisao_macro": "precision_macro",
        "recall_macro": "recall_macro",
        "f1_macro": "f1_macro",
    }
    resultados = cross_validate(
        modelo, X_treino, y_treino, cv=divisao, scoring=metricas, n_jobs=1
    )

    print("Validação cruzada em cinco partes, somente nos dados de treino:")
    for nome in metricas:
        valores = resultados[f"test_{nome}"]
        print(f"{nome}: {valores.mean():.3f} +/- {valores.std():.3f}")

    modelo.fit(X_treino, y_treino)
    previsao = modelo.predict(X_teste)
    print("\nResultado final no teste reservado:")
    print("Matriz de confusão (linhas=real, colunas=previsto):")
    print(confusion_matrix(y_teste, previsao))
    print(classification_report(
        y_teste, previsao, target_names=vinho.target_names,
        digits=3, zero_division=0,
    ))
    print(
        "A validação mostra variação entre divisões. O teste reservado é "
        "usado depois para a avaliação final."
    )


if __name__ == "__main__":
    main()
