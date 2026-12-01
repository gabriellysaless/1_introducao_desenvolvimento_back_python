# Tabuada: Receba um número e exiba a tabuada de 1 a 10 para ele

print("===== Tabuada =====")
continuar = "S"
while continuar == "S":
    
    try: # try: "tente executar o código desse bloco"
        # 1. Receber o número
        numero = int(input("Digite um numero inteiro: ")) 

        # 2. Montar a tabuada
        for i in range(1, 11):
            print(numero * i)
    except ValueError:
            # except: executa o bloco caso aconteça uma excessão específica do try (ex: letras, números decimais ...)
            # ValueError: acontece quando você utiliza uma função ou operação corretamente, mas fornece um valor que ela não consegue processar.
            print("Erro. Escolha um número inteiro!")
    continuar = input("Deseja continuar? (S/N) ").upper()