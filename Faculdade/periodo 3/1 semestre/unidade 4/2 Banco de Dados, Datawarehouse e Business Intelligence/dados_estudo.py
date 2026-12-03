import time

# Base de dados extraída do material de estudo
dados_estudo = [
    {
        "pergunta": "Qual ferramenta foca no nível operacional e possui dados voláteis?",
        "resposta": "OLTP"
    },
    {
        "pergunta": "Qual ferramenta foca no nível estratégico e em dados históricos?",
        "resposta": "OLAP"
    },
    {
        "pergunta": "O Data Warehouse é uma coleção de dados orientada a...",
        "resposta": "assuntos"
    },
    {
        "pergunta": "Qual linguagem é utilizada para acessar bancos de dados relacionais?",
        "resposta": "SQL"
    },
    {
        "pergunta": "O DW integra, limpa e padroniza dados para apoiar a...",
        "resposta": "tomada de decisão"
    },
    {
        "pergunta": "Diferente do banco operacional, o Data Warehouse é não...",
        "resposta": "volátil"
    }
]

def treinar():
    print("=== TREINO DE DIGITAÇÃO: BD, DW E BI ===")
    print("Instruções: Digite a resposta exatamente como ela é.\n")
    
    pontos = 0
    inicio_total = time.time()

    for i, item in enumerate(dados_estudo):
        print(f"Pergunta {i+1}: {item['pergunta']}")
        
        tentativa = input("Sua resposta: ")
        
        if tentativa.lower() == item['resposta'].lower():
            print("✅ Correto!")
            pontos += 1
        else:
            print(f"❌ Errado. A resposta correta era: {item['resposta']}")
        print("-" * 30)

    fim_total = time.time()
    tempo_gasto = round(fim_total - inicio_total, 2)
    
    print(f"\nResultado Final: {pontos}/{len(dados_estudo)}")
    print(f"Tempo total: {tempo_gasto} segundos.")

if __name__ == "__main__":
    treinar()