# Prática 3 — Debug com IA
# Arquivo: debug.py
#
# Este arquivo contém DUAS partes:
#   (1) O código ORIGINAL com erros (comentado) entregue à IA.
#   (2) A versão CORRIGIDA após a análise da IA, executável.
#
# Prompt usado:
# "Identifique o erro, explique a causa e apresente a correção."

# =========================================================================
# (1) CÓDIGO ORIGINAL COM ERROS (comentado para não quebrar a execução)
# =========================================================================
#
# # ENTRADA DE DADOS
# cliente = input("Qual é seu nome? ")
#
# qtd1 = int(input("Quantidade do item 1: "))
# item1 = float(input(Preço do item 1? ))                # ❌ ERRO 1: aspas faltando
#
# qtd2 = int(input("Quantidade do item 2: "))
# item2 = float(input("Preço do item 2? "))
#
# qtd3 = int(input("Quantidade do item 3: "))
# item3 = float(input("Preço do item 3? "))
#
# # CÁLCULOS DOS ITENS
# total_item1 = qtd1 * item1
# total_item2 = qtd2 * item2
# total_item3 = qtd3 * item3
#
# subtotal = total_item1 + total_item2 + total_item3
# imposto = subtotal * 0.10
#
# # DESCONTO
# desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
# desconto = subtotal * (desconto_cupom / 100)          # ❌ ERRO 2: string / int
#
# # TOTAL FINAL
# total = subtotal + imposto - desconto
#
# # EXIBIÇÃO
# linha = "=" * 31
# separador = "-" * 31
#
# print(linha)
# print(f" Cliente: {cliente}")
# print(linha)
# print(f" Item 1:        R$ {total_item1:.2f}")
# print(" Item 2:        R$ {total_item2:.2f}")                   # ❌ ERRO 3: faltando f-string
# print(f" Item 3:        R$ {total_item3:.2f}")
# print(separador)
# print(f" Subtotal:      R$ {subtotal:.2f}")
# print(f" Imposto (10%): R$ {imposto:.2f}")
#
# if desconto_cupom > 0:                                # ❌ ERRO 4: comparando string com int
# print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")  # ❌ ERRO 5: indentação
#
# print(linha)
# print(f" TOTAL:         R$ {round(total, 2):.2f}")
# print(linha)


# =========================================================================
# (2) VERSÃO CORRIGIDA pela IA
# =========================================================================

# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))           # ✅ aspas corrigidas

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

# DESCONTO (convertendo a entrada para float)
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))  # ✅
desconto = subtotal * (desconto_cupom / 100)

# TOTAL FINAL
total = subtotal + imposto - desconto

# EXIBIÇÃO
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")      # ✅ f-string adicionado
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0:                              # ✅ comparação válida (float > int)
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")  # ✅ indentado

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
