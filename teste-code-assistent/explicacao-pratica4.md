# Prática 4 — IA Explicando Código

> Nesta prática, fornecemos à IA o código **refatorado da Prática 2**
> (`refatoracao.py`) e solicitamos: *"Explique este código linha por linha"*.
> O objetivo é validar a capacidade da IA de interpretar código limpo e
> descrever seu funcionamento em detalhes.

## 1. Código analisado

```python
from dataclasses import dataclass


@dataclass
class EstatisticasLista:
    total: float
    media: float
    maior: float
    menor: float


def calcular_estatisticas(numeros: list[float]) -> EstatisticasLista:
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
```

## 2. Explicação linha por linha (resposta da IA)

### Importação

```python
from dataclasses import dataclass
```
Importa o decorator `dataclass` da biblioteca padrão do Python. Ele permite
criar classes simples para armazenar dados sem precisar escrever manualmente
métodos como `__init__`, `__repr__` e `__eq__` — o Python gera tudo isso
automaticamente.

---

### Definição da dataclass

```python
@dataclass
class EstatisticasLista:
```
O decorator `@dataclass` é aplicado à classe logo abaixo. Isso transforma
`EstatisticasLista` em uma classe-container otimizada para armazenar dados
estruturados, com acesso por nome de campo.

```python
    total: float
    media: float
    maior: float
    menor: float
```
Declara os quatro campos da classe e seus tipos. O `@dataclass` usa essas
anotações para gerar automaticamente um construtor:
```python
EstatisticasLista(total=..., media=..., maior=..., menor=...)
```

---

### Definição da função

```python
def calcular_estatisticas(numeros: list[float]) -> EstatisticasLista:
```
Define a função `calcular_estatisticas`. As type hints declaram que:
- O parâmetro `numeros` deve ser uma lista de números.
- O retorno é uma instância de `EstatisticasLista`.

Isso documenta a função e permite que IDEs e linters detectem erros de tipo.

---

### Validação da entrada

```python
    if not numeros:
        raise ValueError("A lista não pode estar vazia.")
```
Verifica se a lista está vazia antes de prosseguir. Em Python, uma lista
vazia é "falsy", então `not numeros` é `True` para `[]`. Se for vazia,
a função lança `ValueError` em vez de quebrar com `IndexError` ou
`ZeroDivisionError` mais adiante.

---

### Inicialização das variáveis

```python
    total = 0.0
    maior = numeros[0]
    menor = numeros[0]
```
- `total = 0.0` começa o acumulador com zero (float, por consistência).
- `maior` e `menor` recebem o **primeiro elemento** da lista. Isso é
  importante: usar `0` como valor inicial seria errado (e se a lista
  só tiver números negativos, o "maior" seria sempre 0, incorretamente).

---

### Loop principal (passada única)

```python
    for numero in numeros:
```
Itera diretamente sobre cada elemento da lista. Isso é mais Pythonico do que
usar `range(len(numeros))` porque o índice não é necessário aqui.

```python
        total += numero
```
Acumula o valor no total. O operador `+=` é equivalente a
`total = total + numero`, mas mais conciso.

```python
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
```
Atualiza `maior` e `menor` se o número atual for maior ou menor que os
valores conhecidos. Note que **tudo isso acontece em um único loop** —
ao contrário do código original, que percorria a lista duas vezes.

---

### Cálculo da média

```python
    media = total / len(numeros)
```
Após o loop, calcula a média dividindo o total pela quantidade de elementos.
A divisão `/` em Python sempre retorna float, então `media` será float.
Como já validamos que a lista não está vazia, não há risco de divisão por zero.

---

### Retorno estruturado

```python
    return EstatisticasLista(
        total=total,
        media=media,
        maior=maior,
        menor=menor,
    )
```
Cria e retorna uma instância de `EstatisticasLista` preenchendo todos os
campos por **nome** (keyword arguments). Isso evita confusão de ordem e
deixa o código autoexplicativo: quem chama a função recebe um objeto com
campos nomeados, em vez de uma tupla anônima como `(346, 34.6, 89, 2)`.

## 3. Conclusão da Prática 4

A IA conseguiu:

1. **Identificar conceitos avançados** — explicou corretamente o papel do
   `@dataclass`, das type hints e do tratamento de erro com `raise`.
2. **Contextualizar o porquê das escolhas** — não apenas descreveu o que
   cada linha faz, mas também explicou por que aquela forma é preferida
   (ex: por que inicializar `maior` e `menor` com `numeros[0]` em vez de `0`).
3. **Manter clareza didática** — usou linguagem simples, com analogias
   (tupla anônima vs. objeto nomeado) e exemplos práticos.
4. **Comparar com o original** — mencionou que o código foi otimizado
   para uma única passagem na lista.

Isso valida o uso da IA como ferramenta de **estudo e revisão de código**,
especialmente para entender código de terceiros ou revisar trabalhos próprios.
