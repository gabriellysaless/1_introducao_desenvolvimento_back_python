# Dado um array de números inteiros, cada elemento aparece duas vezes, exceto um. Encontre aquele único.

meu_arrayzinho = [1, 2, 3, 2, 3, 4, 4]

# 1. Criar um dicionário para contar a quantidade que aparece
quantitativo = {}

# 2. Descobrir qual aparece só uma vez
for i in meu_arrayzinho:
    if i not in quantitativo:
        quantitativo[i] = 1
    else:
        quantitativo[i] += 1

# 3. Mostrar o valor
for chave, valor in quantitativo.items():
    if valor == 1:
        print(f"O valor que não se repete é {chave}")