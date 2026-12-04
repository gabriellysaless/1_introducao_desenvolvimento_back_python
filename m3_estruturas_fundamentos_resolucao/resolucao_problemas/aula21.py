# Soma de 1 a N: Receba um número N e exiba a soma de todos os números de 1 até N.

# 1. Receber um número
numero = int(input("Digite um número inteiro: "))
resultado = 0

# 2. Mostrar a soma
for i in range (1, numero + 1):
    resultado += i
    # 0+1=1, 1+2=3, 3+3=6, 6+4=10, 10+5= 15 ...
print(resultado)