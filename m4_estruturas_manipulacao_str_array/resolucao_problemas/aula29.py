# Dado um array de números inteiros, retorne a soma do menor número e do maior número do array.

numeros_inteiros = [5, 6, 2, 3, 7, 9]

# 1.Ordenar o array
numeros_ordenados = sorted(numeros_inteiros)

# 2.Efetuar a soma do valor na primeira posição e do valor na ultima posição

primeiro_valor = numeros_ordenados[0]
ultimo_valor = numeros_ordenados[-1]

print(primeiro_valor + ultimo_valor)