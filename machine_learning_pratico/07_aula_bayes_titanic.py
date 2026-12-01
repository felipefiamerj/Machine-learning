# Unidade 2 — regra de Bayes em um exemplo calculado à mão
from src.dados import carregar_titanic


def main() -> None:
    dados = carregar_titanic().dropna(subset=["survived", "sex"])
    sobreviveu = dados["survived"] == 1
    mulher = dados["sex"] == "female"
    total = len(dados)

    p_sobreviveu = sobreviveu.sum() / total
    p_mulher_dado_sobreviveu = (mulher & sobreviveu).sum() / sobreviveu.sum()
    p_mulher = mulher.sum() / total
    p_sobreviveu_dado_mulher = (
        p_mulher_dado_sobreviveu * p_sobreviveu / p_mulher
    )

    print(f"P(sobreviveu) = {p_sobreviveu:.3f}")
    print(f"P(mulher | sobreviveu) = {p_mulher_dado_sobreviveu:.3f}")
    print(f"P(mulher) = {p_mulher:.3f}")
    print(f"P(sobreviveu | mulher), por Bayes = {p_sobreviveu_dado_mulher:.3f}")
    print(
        "Conferência pela frequência observada = "
        f"{dados.loc[mulher, 'survived'].mean():.3f}"
    )
    print("O resultado é uma associação observada nesta base, não uma causa.")


if __name__ == "__main__":
    main()
