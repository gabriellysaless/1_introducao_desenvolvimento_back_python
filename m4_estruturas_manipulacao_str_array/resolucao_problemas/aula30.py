# Dado uma string consistindo apenas dos caracteres 'a' e 'b', retorne verdadeiro se cada 'a' aparecer antes de cada 'b' na string. Caso contrário, retorne falso.

minha_string = "aaaaaaabbbbbb"
minha_segunda_string = "abababab"

if "ba" not in minha_string:
    print("Tá certo! Nenhum a após o b")
else:
    print("Errado!! Tem a depois de b!")

if "ba" not in minha_segunda_string:
    print("Tá certo! Nenhum a após o b")
else:
    print("Errado!!! Tem a depois de b!")