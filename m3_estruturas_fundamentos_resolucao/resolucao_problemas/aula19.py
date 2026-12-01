# Aprovado, reprovado ou recuperação:
# Receba a média de um aluno e diga se ele foi aprovado (media >= 7), está de recuperação (media >= 5 e < 7) ou reprovado (media < 5).

print("===== Boletim Escolar =====")

# 1. Receber a nota do aluno
prova1 = float(input("Nota 1ª Prova: ")) # float é usado para números decimais!
prova2 = float(input("Nota 2ª Prova: "))
prova3 = float(input("Nota 3ª Prova: "))

# 2. Calcular média
media = (prova1 + prova2 + prova3)/3

# 3. Mostrar resultado
if media >= 7:
    print(f"Média: {media:.2f}")
    print("Resultado: Aprovado!")
elif media >= 5 and media < 7:
    print(f"Média: {media:.2f}")
    print("Resultado: Recuperação.")
else:
    print(f"Média: {media:.2f}")
    print("Resultado: Reprovado.")
