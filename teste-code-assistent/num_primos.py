# Prática 1 — IA como Copiloto
# Arquivo: num_primos.py
#
# Esta é a versão OTIMIZADA (clean code) gerada pela IA após o pedido:
# "Crie uma função que verifica se um número é primo usando Python"
# seguido de "gere uma versão otimizada e com boas práticas (clean code)".

from math import isqrt


def is_prime(number: int) -> bool:
    """Verifica se um número inteiro é primo.

    Um número primo é maior que 1 e divisível apenas por 1 e por ele mesmo.
    Esta versão otimizada itera apenas até a raiz quadrada do número e
    descarta múltiplos de 2 e 3 antecipadamente, reduzindo a complexidade
    de O(n) para O(√n).

    Args:
        number: O número inteiro a ser verificado.

    Returns:
        True se o número for primo, False caso contrário.

    Examples:
        >>> is_prime(7)
        True
        >>> is_prime(10)
        False
    """
    if number < 2:
        return False
    if number < 4:  # 2 e 3 são primos
        return True
    if number % 2 == 0 or number % 3 == 0:
        return False

    # Verifica apenas divisores da forma 6k ± 1 até √n
    limite = isqrt(number)
    divisor = 5
    while divisor <= limite:
        if number % divisor == 0 or number % (divisor + 2) == 0:
            return False
        divisor += 6

    return True


def main() -> None:
    """Executa testes da função is_prime com uma lista de números."""
    numeros_teste = [1, 2, 3, 4, 5, 7, 9, 11, 15, 17, 20, 23, 97, 100]
    for numero in numeros_teste:
        status = "é primo" if is_prime(numero) else "não é primo"
        print(f"{numero} {status}")


if __name__ == "__main__":
    main()
