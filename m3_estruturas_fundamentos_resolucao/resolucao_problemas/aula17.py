# Escreva um programa que receba três números e mostre o número do meio

# 1. Receber os números separadamente

numero1, numero2, numero3 = map(int, input("Insira três números separados por espaços: ").split()) # Nesse caso usamos map para converter os valores lidos do input de strings para inteiros. Aqui, o map aplica int em cada valor digitado pelo usuário.

# map é usado para aplicar uma função a cada item da coleção de dados e obter um novo resultado.

# 2. Criar uma lógica para ver quem é o segundo maior

meu_array = []
meu_array.append(numero1)
meu_array.append(numero2)
meu_array.append(numero3)

meu_array.sort()

print(meu_array)

# 3. Mostrar na tela quem é o segundo

print(f"O número do meio foi {meu_array[1]}")

# Próximo passo: Fazer com que a pessoa digite quantos números ela desejar e então mostre o número do meio