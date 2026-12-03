# 1. Três variáveis globais do tipo float
num1 = 0.0
num2 = 0.0
num3 = 0.0

def ler_numeros():
    # Usamos 'global' para modificar as variáveis fora da função
    global num1, num2, num3
    
    num1 = float(input("Digite o 1o número: "))
    num2 = float(input("Digite o 2o número: "))
    num3 = float(input("Digite o 3o número: "))
    
    # Impressão usando f-strings (f')
    print(f"Os números lidos são: {num1}, {num2} e {num3}")

def calcular_soma():
    # Variável local para armazenar o cálculo
    soma_local = num1 + num2 + num3
    print(f"A soma é: {soma_local}")

def calcular_media():
    # Variável local para armazenar o cálculo
    media_local = (num1 + num2 + num3) / 3
    print(f"A média é: {media_local}")

# Fluxo de execução (chamadas das funções)
if __name__ == "__main__":
    ler_numeros()
    calcular_soma()
    calcular_media()