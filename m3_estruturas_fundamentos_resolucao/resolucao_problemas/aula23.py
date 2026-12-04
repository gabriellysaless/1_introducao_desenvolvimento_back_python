# Receba uma lista de palavras e ordene-as em ordem alfabética.

# 1. Criar um array vazio para receber as palavras
minhas_palavras = []

# 2. Definir quantas palavras terão o array ou criar um loop para salvar as palavras

# continuar = "S"
# while continuar == "S":
#     palavra = input("Digite uma palavra: ")
#     minhas_palavras.append(palavra)
#     continuar = input("Deseja continuar? S ou N: ").upper()
# print(minhas_palavras)

for i in range(1,6):
    palavra = input("Digite uma palavra: ")
    minhas_palavras.append(palavra)
print(minhas_palavras)

# 3. Ordenar as palavras
minhas_palavras.sort()

# 4. Mostrar em ordem alfabética
print(minhas_palavras)