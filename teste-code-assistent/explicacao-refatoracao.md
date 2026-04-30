# Prática 2 — Análise da Refatoração

> Comparação entre o código original (mal estruturado) e a versão refatorada
> pela IA, destacando as melhorias aplicadas.

## 1. Código original

```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn

x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

## 2. Problemas identificados (conforme pontos de análise do enunciado)

### 2.1 ❌ Nomes de funções e variáveis sem significado
- A função se chama `c` — apenas uma letra.
- Os parâmetros e variáveis são `l`, `t`, `m`, `mx`, `mn`, `i`.
- Na chamada, `x`, `a`, `b`, `c2`, `d` também não dizem nada.
- Para entender o código, é necessário ler tudo e deduzir o propósito.

### 2.2 ❌ Uso inadequado de `range(len(...))` para iterar
```python
for i in range(len(l)):
    if l[i]>mx:
```
Esse padrão é considerado **anti-Pythonico**. O índice `i` só é usado para
acessar `l[i]`. O idiomático em Python é iterar diretamente sobre os elementos:
`for numero in numeros`.

### 2.3 ❌ Retorno de múltiplos valores soltos sem estrutura
```python
return t, m, mx, mn
```
A função retorna uma tupla anônima de 4 elementos. Quem usa precisa lembrar
a ordem exata. Se a ordem mudar ou um campo for adicionado, todo código
consumidor quebra silenciosamente.

### 2.4 ❌ Ausência de docstring e comentários
Não há **nenhuma** documentação. Não dá para saber, sem ler o corpo da função:
- Qual o tipo de dado esperado.
- O que ela retorna.
- Em que ordem vêm os valores retornados.
- Como ela se comporta com lista vazia (na verdade, ela quebra com `IndexError`).

### 2.5 ❌ Nomenclatura genérica de variáveis
A lista `x = [23, 7, 45, ...]` poderia se chamar `notas`, `valores`, `numeros`
— qualquer coisa que indique o que ela representa.

### 2.6 ❌ Ineficiência: dois loops desnecessários
O código original percorre a lista **duas vezes**: uma para somar, outra para
encontrar mín/máx. Isso pode ser feito em um único loop.

### 2.7 ❌ Falta de tratamento de erros
Se a lista estiver vazia, `l[0]` causa `IndexError` e `t/len(l)` causa
`ZeroDivisionError`. O código não trata nenhum dos dois.

## 3. Melhorias aplicadas na refatoração

| # | Melhoria | Antes | Depois |
|---|----------|-------|--------|
| 1 | **Nomes descritivos** | `c`, `l`, `t`, `m`, `mx`, `mn` | `calcular_estatisticas`, `numeros`, `total`, `media`, `maior`, `menor` |
| 2 | **Iteração idiomática** | `for i in range(len(l)): l[i]` | `for numero in numeros: numero` |
| 3 | **Retorno estruturado** | Tupla `(t, m, mx, mn)` | `dataclass` `EstatisticasLista` com campos nomeados |
| 4 | **Documentação** | Nenhuma | Docstring completa + type hints |
| 5 | **Tratamento de erros** | Quebra em runtime | `raise ValueError` para lista vazia |
| 6 | **Eficiência** | 2 loops sobre a lista | 1 loop apenas |
| 7 | **Operadores compostos** | `t = t + l[i]` | `total += numero` |
| 8 | **Função `main()`** | Código solto no módulo | Encapsulado com `if __name__ == "__main__"` |

## 4. Comparação visual lado a lado

### Antes
```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn
```

### Depois
```python
def calcular_estatisticas(numeros: list[float]) -> EstatisticasLista:
    """Calcula total, média, maior e menor valor de uma lista de números."""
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

## 5. Por que a versão refatorada é superior

1. **Auto-documentação** — ao ler `calcular_estatisticas(numeros)` já se
   entende o propósito.
2. **Segurança** — type hints e tratamento de erro evitam falhas silenciosas.
3. **Manutenibilidade** — adicionar um campo novo (ex: `mediana`) é trivial
   com `dataclass`; código consumidor continua funcionando.
4. **Performance** — um único loop em vez de dois.
5. **Estilo Pythonico** — segue PEP 8 e PEP 20 ("The Zen of Python").
6. **Testabilidade** — com nomes claros e retorno estruturado, escrever
   testes unitários se torna trivial.

## 6. Conclusão

A refatoração não muda o comportamento essencial do código — ele continua
calculando os mesmos valores — mas transforma um código **funcional porém
ilegível** em um código **funcional, seguro e profissional**. A IA demonstrou
bom domínio das convenções Pythonicas e cobriu todos os pontos críticos do
código original.
