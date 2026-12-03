# =========================================
# DESAFIO - SISTEMAS DE NUMERAÇÃO
# =========================================

print("===================================")
print(" RELATÓRIO DE SOMA DE ITENS ")
print("===================================")

# ============================
# Valores recebidos
# ============================

binario = "10101"
octal = "73"
hexadecimal = "C4A"

# ============================
# Conversão para decimal
# ============================

decimal_binario = int(binario,2 )
decimal_octal = int(octal, 8)
decimal_hexadecimal = int(hexadecimal, 16)

print("\nValores convertidos para decimal:")

print("Binario:", binario, "=", decimal_binario:)
print("Octal:", octal, "=", decimal_octal)
print("Hexadecimal:", hexadecimal, "=", decimal_hexadecimal)

# ============================
# Soma dos valores
# ============================

soma = decimal_binario + decimal_octal + decimal_hexadecimal

print("\nSoma total em deciamal:", soma)

# ============================
# Função decimal -> romano
# ============================

def decimal_para_romano(numero):
    valores = [
        (1000,"M"),
        (900,"CM"),
        (500,"D"),
        (400,"CD"),
        (100,"C"),
        (90,"XC"),
        (50,"L"),
        (40,"XL"),
        (10,"X"),
        (9,"IX"),
        (5,"V"),
        (4,"IV"),
        (1,"I")
    ]

    romano = "" 

    for valor, simbolo in valores:
        while numero >= valor:
            romano += simbolo
            numero -= valor
    return romano

# ============================
# Conversão final
# ============================

romano = decimal_para_romano(soma)

print("RResultado em números romanos:", romano)

print("\n Relatorio gerado com sucesso. ")