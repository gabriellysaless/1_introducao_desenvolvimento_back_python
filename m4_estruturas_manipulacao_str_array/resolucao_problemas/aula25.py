# Dado um endereço IP válido (IPv4), retorne uma versão ajustada desse endereço IP.
# Um endereço IP ajustado substitui cada ponto "." por "[.]".

# Endereço Original = 1.1.1.1
# Endereço Ajustado = 1[.]1[.]1[.]1

# 1. Receber a string com o nosso endereço
endereco_ip = input("Digite um id: ")
print(endereco_ip)

# 2. Fazer a operação para substituir os pontos por colchetes e ponto [.]

novo_endereco_ip = ""
for i in endereco_ip:
    if i == ".":
        i = "[.]"
    novo_endereco_ip += i

# 3. Mostrar o resultado

print(f"Endereço original: {endereco_ip}")

print(f"Novo endereço: {novo_endereco_ip}")
