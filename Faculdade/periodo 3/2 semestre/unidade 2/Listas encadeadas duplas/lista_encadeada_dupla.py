# ============================================================
#  LISTA ENCADEADA DUPLA — baseada no PDF "Listas Encadeadas Duplas"
#  Cada nó guarda dados de um Aluno e dois ponteiros: ant e prox
# ============================================================

# ---------- Estruturas ----------

class Aluno:
    """Equivale ao typedef struct Aluno do PDF."""
    def __init__(self, nome: str, nota: float, turma: int):
        self.nome  = nome
        self.nota  = nota
        self.turma = turma

    def __str__(self):
        return f"{self.nome:<15} nota={self.nota:.1f}  turma={self.turma}"
# ================================================================
#   LISTA ENCADEADA DUPLA — DO ZERO AO AVANÇADO
#   Baseado no PDF "Listas Encadeadas Duplas" (UNISUAM)
#   Cada seção é um nível. Rode e leia os comentários!
# ================================================================


# ════════════════════════════════════════════════════════════════
#  NÍVEL 0 — O QUE É UM PONTEIRO? (conceito base)
# ════════════════════════════════════════════════════════════════
#
#  Em C você usa ponteiros de memória explicitamente.
#  Em Python, toda variável que aponta para um objeto JÁ É um ponteiro.
#
#  Exemplo visual:
#
#   a = [1, 2, 3]   →  'a' guarda o ENDEREÇO da lista, não a lista em si
#   b = a           →  'b' aponta para o MESMO lugar que 'a'
#
#  Isso é exatamente o que usaremos nos nós da lista!

print("=" * 60)
print("  NÍVEL 0 — Entendendo ponteiros em Python")
print("=" * 60)

a = [1, 2, 3]
b = a               # b aponta para o mesmo objeto
b.append(4)
print(f"a = {a}")   # [1, 2, 3, 4]  ← a também mudou!
print(f"b = {b}")   # [1, 2, 3, 4]
print("'a' e 'b' apontam para o mesmo objeto?", a is b)
print()
# Conclusão: em Python, variáveis são ponteiros. Quando dizemos
# nodo.prox = outro_nodo, estamos fazendo exatamente isso!


# ════════════════════════════════════════════════════════════════
#  NÍVEL 1 — CRIANDO UM NÓ SIMPLES
# ════════════════════════════════════════════════════════════════
#
#  Um nó é a unidade básica da lista.
#  Pense nele como uma caixa com:
#    [ dado | ant | prox ]
#      ↑       ↑     ↑
#   valor  anterior próximo