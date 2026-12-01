# Aula 1 — reconhecer o tipo do problema antes de escolher um algoritmo
# Execute: python 00_aula_01_tipos_de_problema.py

exemplos = [
    {
        "problema": "Prever se um cliente vai cancelar",
        "entradas": ["tempo de contrato", "uso", "reclamações"],
        "rotulo": "cancelou: sim ou não",
        "tipo": "classificação",
    },
    {
        "problema": "Estimar o preço de uma casa",
        "entradas": ["área", "quartos", "bairro"],
        "rotulo": "preço em reais",
        "tipo": "regressão",
    },
    {
        "problema": "Encontrar perfis de clientes",
        "entradas": ["frequência", "gasto", "categorias compradas"],
        "rotulo": None,
        "tipo": "agrupamento (não supervisionado)",
    },
]

for numero, exemplo in enumerate(exemplos, start=1):
    print(f"\nExemplo {numero}: {exemplo['problema']}")
    print(f"  Entradas: {', '.join(exemplo['entradas'])}")
    print(f"  Rótulo conhecido: {exemplo['rotulo'] or 'não há'}")
    print(f"  Tipo de problema: {exemplo['tipo']}")

print("\nAgora tente sem olhar a resposta:")
print("1. Prever se uma mensagem é spam ou legítima.")
print("2. Prever quantas vendas ocorrerão amanhã.")
print("3. Separar notícias por assunto sem receber categorias prontas.")
print("\nAnote sua resposta no DIARIO_DE_ESTUDO.md.")
