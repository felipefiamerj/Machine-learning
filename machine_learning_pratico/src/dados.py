from pathlib import Path

import pandas as pd


RAIZ = Path(__file__).resolve().parents[1]
PASTA_DADOS = RAIZ / "data"
ARQUIVO_TITANIC = PASTA_DADOS / "titanic.csv"
URL_TITANIC = (
    "https://raw.githubusercontent.com/mwaskom/seaborn-data/"
    "master/titanic.csv"
)


def carregar_titanic() -> pd.DataFrame:
    # Lê a cópia local; na primeira execução, baixa a base educacional.
    PASTA_DADOS.mkdir(parents=True, exist_ok=True)

    if not ARQUIVO_TITANIC.exists():
        print("Baixando a base didática Titanic...")
        try:
            dados = pd.read_csv(URL_TITANIC)
            dados.to_csv(ARQUIVO_TITANIC, index=False)
        except Exception as erro:
            raise RuntimeError(
                "Não consegui baixar a base. Verifique a internet ou baixe "
                f"o CSV de {URL_TITANIC} e salve em {ARQUIVO_TITANIC}."
            ) from erro

    dados = pd.read_csv(ARQUIVO_TITANIC)
    if "survived" not in dados.columns:
        raise ValueError(
            "O CSV não contém a coluna 'survived'. Confira se baixou o "
            "arquivo Titanic correto."
        )
    return dados
