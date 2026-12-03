from src.generator import gerar_dados
from src.preprocessing import carregar_e_limpar_dados
from src.analysis import calcular_gastos
from src.visualization import plotar_consumo


def main():
    gerar_dados()
    df = carregar_e_limpar_dados()
    df = calcular_gastos(df)
    plotar_consumo(df)

if __name__=="__main__":
    main()