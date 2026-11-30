# Par ou Ímpar: Receba um número e exiba se ele é par ou ímpar

print("===== Par ou Ímpar? =====")
continuar = "S"
while continuar == "S":
    # 1. Receber número
    numero = int(input("Digite um número: "))

    # 2. Verificar e exibir se é par ou ímpar
    if numero % 2 == 0:
        print(f"O número escolhido ({numero}) é par.")
    else:
        print(f"O número escolhido ({numero}) é ímpar.")

    continuar = input("Deseja continuar? S ou N: ")
