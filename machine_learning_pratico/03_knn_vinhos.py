from sklearn.datasets import load_wine
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main() -> None:
    vinho = load_wine(as_frame=True)
    X = vinho.data
    y = vinho.target

    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    # Referência: kNN calcula distâncias nos valores sem padronização.
    sem_escala = KNeighborsClassifier(n_neighbors=5)
    sem_escala.fit(X_treino, y_treino)
    previsao_sem_escala = sem_escala.predict(X_teste)

    # A escala aprende apenas com os exemplos de treino.
    com_escala = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5),
    )
    com_escala.fit(X_treino, y_treino)
    previsao_com_escala = com_escala.predict(X_teste)

    print("Acurácia do kNN sem padronização:")
    print(f"{accuracy_score(y_teste, previsao_sem_escala):.3f}")

    print("\nAcurácia do kNN com StandardScaler na Pipeline:")
    print(f"{accuracy_score(y_teste, previsao_com_escala):.3f}")

    print(
        "\nExperimente k = 3, 7 e 11. Mantenha a mesma divisão dos dados "
        "para a comparação ser justa."
    )


if __name__ == "__main__":
    main()
