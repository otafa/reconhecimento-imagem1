# Prática 3 — Análise da Depuração com IA

> Documento gerado a partir da interação com a IA para identificar e corrigir
> erros em um código Python contendo defeitos propositais.

## 1. Código entregue à IA

Trecho de um sistema simples de venda com cálculo de subtotal, imposto e
desconto. Foram inseridos erros intencionais para análise:

```python
# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input(Preço do item 1? ))

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))
# ... (restante do código)

desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)

print(f" Item 1:        R$ {total_item1:.2f}")
print(" Item 2:        R$ {total_item2:.2f}")
print(f" Item 3:        R$ {total_item3:.2f}")

if desconto_cupom > 0:
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

## 2. Resposta da IA — Erros identificados

A IA encontrou **cinco problemas** distintos:

---

### 🐞 Erro 1 — SyntaxError: aspas faltando no `input`

**Localização:** linha do item 1
```python
item1 = float(input(Preço do item 1? ))
```

**Causa:** O texto que deveria ser exibido como prompt do `input` está
**sem aspas**. O Python tenta interpretar `Preço do item 1?` como código
(variáveis e operadores), o que gera um `SyntaxError: invalid syntax` antes
mesmo do programa começar a executar.

**Correção:**
```python
item1 = float(input("Preço do item 1? "))
```

---

### 🐞 Erro 2 — TypeError: divisão entre string e número

**Localização:** cálculo do desconto
```python
desconto_cupom = (input("Você tem um cupom..."))
desconto = subtotal * (desconto_cupom / 100)
```

**Causa:** A função `input()` **sempre retorna uma string**, mesmo que o
usuário digite um número. Tentar dividir uma string por `100` causa
`TypeError: unsupported operand type(s) for /: 'str' and 'int'`.

**Correção:** converter explicitamente para `float`:
```python
desconto_cupom = float(input("Você tem um cupom..."))
desconto = subtotal * (desconto_cupom / 100)
```

---

### 🐞 Erro 3 — Lógica: f-string sem o prefixo `f`

**Localização:** linha do "Item 2"
```python
print(" Item 2:        R$ {total_item2:.2f}")
```

**Causa:** Falta o prefixo `f` antes da string. Sem ele, o Python imprime
literalmente `{total_item2:.2f}` em vez de substituir pelo valor da variável.
Não gera erro de execução, mas o resultado está incorreto.

**Correção:**
```python
print(f" Item 2:        R$ {total_item2:.2f}")
```

---

### 🐞 Erro 4 — TypeError: comparação entre string e número

**Localização:** verificação do desconto
```python
if desconto_cupom > 0:
```

**Causa:** Como `desconto_cupom` ainda era uma string (no código original
não havia sido convertida para `float`), comparar com o inteiro `0` gera
`TypeError`. Esse erro fica resolvido automaticamente ao corrigir o **Erro 2**.

---

### 🐞 Erro 5 — IndentationError: bloco do `if` sem indentação

**Localização:** linha logo após o `if`
```python
if desconto_cupom > 0:
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

**Causa:** Em Python, o corpo de um bloco (`if`, `for`, `def`, etc.) deve ser
**indentado**. Sem indentação, o Python gera
`IndentationError: expected an indented block`.

**Correção:**
```python
if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

---

## 3. Versão final corrigida

```python
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))           # ✅ aspas

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

desconto_cupom = float(input("Você tem um cupom...: "))   # ✅ float
desconto = subtotal * (desconto_cupom / 100)
total = subtotal + imposto - desconto

linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")     # ✅ f-string
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")  # ✅ indentação

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
```

## 4. Resumo dos erros

| # | Tipo | Onde | Detectado em |
|---|------|------|--------------|
| 1 | `SyntaxError` | `input(Preço...)` sem aspas | Carregamento do arquivo |
| 2 | `TypeError` | `string / int` no desconto | Runtime |
| 3 | Lógica | f-string sem o `f` | Runtime (saída incorreta) |
| 4 | `TypeError` | `string > int` no `if` | Runtime |
| 5 | `IndentationError` | bloco do `if` sem indentação | Carregamento do arquivo |

## 5. Lições aprendidas

| Tipo de erro | Como detectar | Quando ocorre |
|--------------|---------------|---------------|
| **SyntaxError / IndentationError** | O Python recusa rodar o arquivo | Antes da execução |
| **TypeError** | Em runtime, ao operar tipos incompatíveis | Durante a execução |
| **Erro lógico** | Apenas em runtime, em casos específicos | Durante a execução |

**Insight:** a IA conseguiu identificar tanto erros que o interpretador
acusaria automaticamente (sintaxe e indentação) quanto erros mais sutis
de tipos e de lógica (f-string sem prefixo). Além disso, agrupou os erros
por causa raiz — por exemplo, percebeu que ao corrigir o `Erro 2`
(conversão para `float`), o `Erro 4` (comparação) era resolvido junto.
