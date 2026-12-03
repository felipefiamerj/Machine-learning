# Simulação de uma tabela não normalizada

dados = [
    {
        "cod_projeto": "PJ554",
        "tipo": "Desenvolvimento",
        "descricao": "Sistema de estoque",
        "cod_empregado": 1,
        "nome": "João",
        "categoria": "A1",
        "salario": 6
    },
    {
        "cod_projeto": "PJ554",
        "tipo": "Desenvolvimento",
        "descricao": "Sistema de estoque",
        "cod_empregado": 2,
        "nome": "Maria",
        "categoria": "A1",
        "salario": 6
    }
]

print("Tabela original (não normalizada)")
for linha in dados:
    print(linha)

########################################
# Exercício 2 - Separar tabela em 1FN
########################################

# Separação de dados em duas tabelas (1FN)

projetos = [
    {"cod_projeto": "PJ554", "tipo": "Desenvolvimento", "descricao": "Sistema de estoque"}
]

empregados = [
    {"cod_empregado": 1, "nome": "João", "categoria": "A1", "salario": 6},
    {"cod_empregado": 2, "nome": "Maria", "caregoria": "A1", "salario": 6}
]

print("Tabela Projetos")
for p in projetos:
    print(p)

print("\nTabela Empregados")
for e in empregados:
    print(e)

########################################
# Exercício 3 - Criar tabela de relacionamento
########################################
# 
# Tabela de relacionamento entre projeto e empregado

alocacoes = [
    {"cod_projeto": "PJ554", "cod_empregado": 1, "tempo_alocado": 12},
    {"cod_projeto": "PJ554", "cod_empregado": 2, "tempo_alocado": 12}
]

print("\nTabela Alocacao")
for a in alocacoes:
    print(a)

###################################################
# Exercício 4 — Detectar redundância automaticamente
###################################################

projetos = [
    "PJ554",
    "PJ554",
    "PJ554",
    "PF380"
]

vistos = set()

for projeto in projetos:
    if projeto in projetos:
        print("Projeto duplicado encontrato:", projeto)
    else:
        vistos.add(projeto)

####################################################################
# Exercício 5 — Simular dependência funcional
####################################################################

categorias = {
    "A1":6,
    "A2":5,
    "B2":4,
    "B4":3
}

categoria = "A1"

salario = categorias[categoria]
print("Categoria:", categoria)
print("Salario:", salario)

##################################################################
# Exercício 6 — Simular normalização completa
##################################################################


projetos = [
    {"id": "PJ554", "descricao": "Sistema de estoque"}
]

empregados = [
    {"id": 1, "nome": "Joao", "categoria": "A1"},
    {"id": 2, "nome": "Maria", "categoria": "A1"}
]

categorias = {
    "A1": 6,
    "A2": 5,
    "B2": 4,
    "B4": 3
}
alocacoes = [
    {"cod_projeto": "PJ554", "cod_empregado": 1, "tempo_alocado": 12},
    {"cod_projeto": "PJ554", "cod_empregado": 2, "tempo_alocado": 12}
]
print("Banco normalizado carregado com sucesso")