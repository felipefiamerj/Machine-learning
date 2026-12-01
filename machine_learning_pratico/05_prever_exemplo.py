import joblib
import pandas as pd

from src.dados import RAIZ


def main() -> None:
    arquivo_modelo = RAIZ / "artefatos" / "modelo_titanic.joblib"
    if not arquivo_modelo.exists():
        raise FileNotFoundError(
            "Rode primeiro python 02_treinar_e_avaliar.py para criar o modelo."
        )

    modelo = joblib.load(arquivo_modelo)

    # Exemplo fictício. Mude os valores para observar como a estimativa muda.
    passageiro = pd.DataFrame(
        [
            {
                "pclass": 3,
                "age": 28,
                "sibsp": 0,
                "parch": 0,
                "fare": 15.50,
                "sex": "female",
                "embarked": "S",
            }
        ]
    )

    classe = int(modelo.predict(passageiro)[0])
    probabilidade = float(modelo.predict_proba(passageiro)[0, 1])

    print("Exemplo de previsão didática")
    print(f"Classe prevista: {classe} (1 = sobreviveu; 0 = não sobreviveu)")
    print(f"Probabilidade estimada de sobrevivência: {probabilidade:.1%}")
    print("Probabilidade do modelo não é certeza nem explicação causal.")


if __name__ == "__main__":
    main()
