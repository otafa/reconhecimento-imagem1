# Explicação — Função `is_prime` (Verificação de Número Primo)

> Documento gerado pela IA na **Prática 1 — IA como Copiloto**.
> Esta é a versão reescrita após a otimização do código (clean code),
> conforme solicitado no enunciado.

## 1. Contexto

Um **número primo** é um inteiro maior que 1 que possui apenas dois divisores:
o número 1 e ele mesmo. Exemplos: 2, 3, 5, 7, 11, 13...

A função `is_prime(number)` recebe um inteiro e retorna `True` se ele for primo,
ou `False` caso contrário.

## 2. Código analisado

```python
from math import isqrt


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    if number < 4:
        return True
    if number % 2 == 0 or number % 3 == 0:
        return False

    limite = isqrt(number)
    divisor = 5
    while divisor <= limite:
        if number % divisor == 0 or number % (divisor + 2) == 0:
            return False
        divisor += 6

    return True
```

## 3. Explicação linha a linha

### `from math import isqrt`
Importa a função `isqrt`, que retorna a **raiz quadrada inteira** de um número.
É mais rápida e precisa que `int(math.sqrt(n))`, pois evita problemas de
arredondamento com números de ponto flutuante.

### `def is_prime(number: int) -> bool:`
Define a função `is_prime`. As **type hints** (`int` e `bool`) deixam explícito
que a função recebe um inteiro e retorna um booleano — ajuda na legibilidade
e em ferramentas de análise estática.

### `if number < 2: return False`
Por definição, números menores que 2 (ou seja, 1, 0 e negativos) **não são primos**.
Esse é o primeiro caso-base.

### `if number < 4: return True`
Cobre os casos `2` e `3`, que são primos. Tratá-los aqui evita falsos negativos
nas otimizações seguintes (que assumem `number ≥ 5`).

### `if number % 2 == 0 or number % 3 == 0: return False`
Descarta de imediato qualquer múltiplo de 2 ou de 3. Como mais da metade dos
inteiros se enquadra nesse caso, isso elimina muitas verificações desnecessárias.

### `limite = isqrt(number)`
Define o **limite superior** da busca por divisores. Não é necessário testar
divisores além de √n, pois se `n = a × b` e ambos fossem maiores que √n, o
produto seria maior que n. Isso reduz a complexidade de O(n) para **O(√n)**.

### `divisor = 5`
Começa a busca em 5, pois 2 e 3 já foram tratados.

### `while divisor <= limite:`
Loop principal: continua enquanto o divisor não ultrapassar √n.

### `if number % divisor == 0 or number % (divisor + 2) == 0: return False`
Aqui está o truque da otimização **6k ± 1**: todo número primo maior que 3
pode ser escrito na forma 6k−1 ou 6k+1. Por isso testamos apenas
`divisor` (5, 11, 17...) e `divisor + 2` (7, 13, 19...), pulando os outros.

### `divisor += 6`
Avança 6 unidades por iteração, mantendo o padrão 6k ± 1.

### `return True`
Se nenhum divisor foi encontrado até √n, o número é primo.

## 4. Por que esta versão é otimizada (clean code)

| Aspecto | Versão inicial | Versão otimizada |
|--------|----------------|------------------|
| Complexidade | O(n) | **O(√n)** |
| Tipagem | Sem type hints | Com `int` / `bool` |
| Documentação | Sem docstring | **Docstring completa** com exemplos |
| Tratamento de pares | Itera sobre todos | Descarta múltiplos de 2 e 3 cedo |
| Nomenclatura | `eh_primo` (PT-BR) | `is_prime` (padrão Python/PEP 8) |
| Estrutura | Lógica solta | Função `main()` separada |

## 5. Conclusão

A versão otimizada aplica três princípios fundamentais de **clean code**:

1. **Eficiência** — reduz drasticamente o número de operações com a otimização 6k ± 1.
2. **Legibilidade** — type hints, docstring e nomes em inglês padrão.
3. **Robustez** — trata todos os casos-base de forma explícita e organizada.
