# Dado um array de inteiros, um inteiro sortudo e um inteiro que tem uma frequência no array igual ao seu valor

meu_arrayzinho = [1, 2, 3, 2, 5, 3, 3, 4]

# !. Criar um dicionário para adicionar todos os valores
quantitativo = {}

# 2. Contar quantas vezes cada numero aparece no array
for i in meu_arrayzinho:
    if i not in quantitativo:
        quantitativo[i] = 1
    else:
        quantitativo[i] += 1

# 3. Descobrir quais números repetem a mesma frequência de seu valor e mostrá-los
frequencia_igual = []
for chave, valor in quantitativo.items():
    if chave == valor:
        frequencia_igual.append(chave)

print(f"Os números que tem sua frequência igual ao seu valor são: {frequencia_igual}")