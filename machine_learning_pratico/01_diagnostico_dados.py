import pandas as pd

from src.dados import carregar_titanic


def main() -> None:
    dados = carregar_titanic()

    print("\n=== Formato da base ===")
    print(f"Linhas: {dados.shape[0]} | Colunas: {dados.shape[1]}")

    print("\n=== Primeiras linhas ===")
    print(dados.head())

    print("\n=== Tipos e valores ausentes ===")
    resumo = pd.DataFrame(
        {
            "tipo": dados.dtypes.astype(str),
            "ausentes": dados.isna().sum(),
            "percentual_ausente": (dados.isna().mean() * 100).round(1),
            "valores_unicos": dados.nunique(dropna=True),
        }
    )
    print(resumo.sort_values("percentual_ausente", ascending=False))

    print("\n=== Duplicatas ===")
    print(f"Linhas duplicadas: {dados.duplicated().sum()}")

    print("\n=== Distribuição do alvo survived ===")
    print(dados["survived"].value_counts(dropna=False))
    print((dados["survived"].value_counts(normalize=True) * 100).round(1))

    print("\n=== Resumo numérico ===")
    print(dados.describe().T)

    # IQR localiza valores que merecem investigação; não apaga linhas.
    if "fare" in dados:
        q1 = dados["fare"].quantile(0.25)
        q3 = dados["fare"].quantile(0.75)
        limite = q3 + 1.5 * (q3 - q1)
        quantidade = (dados["fare"] > limite).sum()
        print(
            "\n=== Tarifa: triagem de valores extremos ===\n"
            f"Limite superior de IQR: {limite:.2f}\n"
            f"Registros acima do limite: {quantidade}"
        )

    print(
        "\nPerguntas para seu diário:\n"
        "1. Qual coluna queremos prever?\n"
        "2. Quais colunas têm ausentes?\n"
        "3. Você apagaria as tarifas altas? Por quê?\n"
        "4. Qual risco existe se a coluna 'alive' for usada como previsão?"
    )


if __name__ == "__main__":
    main()
