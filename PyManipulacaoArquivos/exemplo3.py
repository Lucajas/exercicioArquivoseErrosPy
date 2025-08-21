lista_linhas = []

with open('texto.txt', 'r') as arquivo:
    for linha in arquivo:
        lista_linhas.append(linha.rstrip())

print(lista_linhas)