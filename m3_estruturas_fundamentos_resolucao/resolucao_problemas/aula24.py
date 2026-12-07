# Receba um número e determine se ele é um palíndromo (lê-se igual de trás para frente)

# 1. Receber o número
numero = int(input("Digite um número inteiro: ")) 

# 2. Determinar se é palíndromo e mostrar resultado
numero_string = str(numero) # passamos para string porque somente assim podemos invertê-lo

if numero_string == numero_string[::-1]:
    print(f"O número {numero} é um palíndromo!")
else:
    print(f"O número {numero} não é um palíndromo!")