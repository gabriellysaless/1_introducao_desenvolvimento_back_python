# Dado um array de números inteiros, retorne quantos deles contém um número par de dígitos.

# 1. Criar um novo array de strings que vai ter os mesmos valores do primeiro array, porém como strings
nums_str = ["12", "345", "2", "6", "7896"]

# 2. Fazer um looping dentro do novo_array para fazer a verificação de números com dígitos pares
# 3. Fazer a contagem e mostrar o resultado
contador = 0

for i in nums_str:
    if len(i) % 2 == 0:
        contador += 1

# Ou convertendo para string dentro do looping
""" 
    nums = [12, 345, 2, 6, 7896]
    for i in nums:
        if len(str(i)) % 2 == 0:
            contador += 1
"""

print(f"Existem {contador} números com dígitos pares")
