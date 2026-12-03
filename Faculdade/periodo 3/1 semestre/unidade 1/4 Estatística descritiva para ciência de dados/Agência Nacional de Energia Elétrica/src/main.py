import pandas as pd
from pathlib import Path

from src.analise_estatistica import calcular_estatisticas
from grafico import gerar_boxplot, gerar_grafico_medias, gerar_consumo_temporal


def main():
    BASE_DIR = Path(__file__).resolve().parent.parent  # pasta raiz do projeto

    caminho_arquivo = BASE_DIR / "dados" / "consumo.xlsx"
    pasta_graficos = BASE_DIR / "outputs" / "graficos"
    pasta_graficos.mkdir(parents=True, exist_ok=True)

    df = pd.read_excel(caminho_arquivo)

    # Limpeza
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
    df_numerico = df.select_dtypes(include=["number"])

    estatisticas = calcular_estatisticas(df_numerico)
    estatisticas.to_excel(BASE_DIR / "outputs" / "resultado_estatisticas.xlsx")

    gerar_boxplot(df_numerico, pasta_graficos / "boxplot_grupos.png")
    gerar_grafico_medias(estatisticas, pasta_graficos / "medias_grupos.png")
    gerar_consumo_temporal(df_numerico, pasta_graficos / "consumo_temporal.png")

    print("✅ Análise finalizada com sucesso!")
    print("📁 Estatísticas salvas em: outputs/resultado_estatisticas.xlsx")
    print("📊 Gráficos salvos em: outputs/graficos/")


if __name__ == "__main__":
    main()
