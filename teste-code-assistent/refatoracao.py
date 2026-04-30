# Prática 2 — Refatoração
# Arquivo: refatoracao.py
#
# CÓDIGO ORIGINAL fornecido (mal estruturado):
# -----------------------------------------------------------
# def c(l):
#     t=0
#     for i in range(len(l)):
#         t=t+l[i]
#     m=t/len(l)
#     mx=l[0]
#     mn=l[0]
#     for i in range(len(l)):
#         if l[i]>mx:
#             mx=l[i]
#         if l[i]<mn:
#             mn=l[i]
#     return t,m,mx,mn
#
# x=[23,7,45,2,67,12,89,34,56,11]
# a,b,c2,d=c(x)
# print("total:",a)
# print("media:",b)
# print("maior:",c2)
# print("menor:",d)
# -----------------------------------------------------------
#
# Prompt usado: "Refatore aplicando boas práticas de legibilidade e nomenclatura"

from dataclasses import dataclass


@dataclass
class EstatisticasLista:
    """Agrupa as estatísticas básicas calculadas sobre uma lista numérica."""
    total: float
    media: float
    maior: float
    menor: float


def calcular_estatisticas(numeros: list[float]) -> EstatisticasLista:
    """Calcula total, média, maior e menor valor de uma lista de números.

    Percorre a lista uma única vez, somando os elementos e identificando
    simultaneamente o maior e o menor valor. Lança ValueError caso a lista
    esteja vazia, evitando divisão por zero no cálculo da média.

    Args:
        numeros: Lista não vazia de números (int ou float).

    Returns:
        Um objeto EstatisticasLista contendo:
            - total: soma de todos os elementos
            - media: média aritmética
            - maior: maior valor da lista
            - menor: menor valor da lista

    Raises:
        ValueError: Se a lista estiver vazia.

    Examples:
        >>> calcular_estatisticas([10, 20, 30])
        EstatisticasLista(total=60, media=20.0, maior=30, menor=10)
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia.")

    total = 0.0
    maior = numeros[0]
    menor = numeros[0]

    for numero in numeros:
        total += numero
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero

    media = total / len(numeros)

    return EstatisticasLista(total=total, media=media, maior=maior, menor=menor)


def main() -> None:
    """Demonstra o uso da função calcular_estatisticas."""
    notas = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
    estatisticas = calcular_estatisticas(notas)

    print(f"Total: {estatisticas.total}")
    print(f"Média: {estatisticas.media:.2f}")
    print(f"Maior: {estatisticas.maior}")
    print(f"Menor: {estatisticas.menor}")


if __name__ == "__main__":
    main()
