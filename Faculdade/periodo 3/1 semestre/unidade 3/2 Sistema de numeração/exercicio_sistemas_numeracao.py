# =====================================
# EXERCICIO - SISTEMAS DE NUMERAÇÃO
# Baseado no PDF da faculdade
# =====================================

print("=====================================")
print(" Conversão de sistemas numéricos")
print("=====================================")

# =========================
# FUNÇÕES DE CONVERSÃO
# =========================

def binario_para_decimal(numero):
    return int(numero,2)

def octal_para_decimal(numero):
    return int(numero, 8)

def hexadecimal_para_decimal(numero):
    return int(numero, 16)

# =========================
# CONVERSÃO DECIMAL -> ROMANO
# =========================

def decimal_para_romano(numero):
    
    valores = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]

    resultado = ""

    for valor, simbolo in valores:
        while numero >= valor:
            resultado += simbolo
            numero -= valor

    return resultado

# =========================
# CONVERSÃO DECIMAL -> ROMANO
# =========================

binario = "10101"
octal = "73"
hexadecimal = "C4A"

# =========================
# CONVERSÕES
# =========================

decimal_binario = binario_para_decimal(binario)
decimal_octal = octal_para_decimal(octal)
decimal_hex = hexadecimal_para_decimal(hexadecimal)

print("n\ Conversões para decimal")

print("Binário:", binario, "-> Decimal:", decimal_binario)
print("Octal:", octal, "->", decimal_octal)
print("Hexadecimal:", hexadecimal, "->", decimal_hex)

# =========================
# SOMA
# =========================

soma = decimal_binario + decimal_octal + decimal_hex
print("\nSoma total em decimal:", soma)

# =========================
# CONVERSÃO PARA ROMANO
# =========================

romano = decimal_para_romano(soma)

print("Resultado em numeros romanos:", romano)
print("\nPrograma finalizado")