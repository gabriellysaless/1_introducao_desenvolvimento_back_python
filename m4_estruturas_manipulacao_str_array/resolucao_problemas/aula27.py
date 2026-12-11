# Você recebe uma array de números inteiros
# Os elementos únicos de um array são elementos que aparecem exatamente uma vez no array
# Retorne a soma de todos os elementos únicos do array.

meu_arrayzinho = [1, 5, 5, 4, 9, 6, 6, 9, 7, 2]

# 1. Criar uma estrutura de dados (dicionário) para adicionar a quantidade de cada valor (chave e valor)
meu_dicionariozinho = {}

for i in meu_arrayzinho:
    if i not in meu_dicionariozinho:
        meu_dicionariozinho[i] = 1
    else:
        meu_dicionariozinho[i] += 1

# PARA NÃO ESQUECER: chaves {} criam um dicionário novo (ou um conjunto/set), enquanto colchetes [] acessam ou criam um item dentro de um dicionário existente.

# 2. Encontrar os valores que aparecem uma única vez
# 3. Fazer as somas das chaves que aparecem uma única vez

# FORMA QUE EU FIZ
soma_valores_unicos = 0

for i in meu_dicionariozinho:
    if meu_dicionariozinho[i] == 1:
        soma_valores_unicos += i
print(soma_valores_unicos)

# FORMA QUE O PROFESSOR FEZ
soma_valores_unicos = 0

for chave, valor in meu_dicionariozinho.items(): #precisa do itens para acessar todos os itens
    if valor == 1:
        soma_valores_unicos += chave
print(soma_valores_unicos)