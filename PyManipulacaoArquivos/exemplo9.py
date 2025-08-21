import os

arquivo = 'texto.txt'

if not os.path.isfile(arquivo):
    print(f"O arquivo '{arquivo}' não foi encontrado.")
else:
    with open(arquivo, 'r') as f:
        linhas = f.readlines()
        numLinhas = len(linhas)
        numPalavras = sum(len(linha.split()) for linha in linhas)
    print(f"Total de linhas: {numLinhas}")
    print(f"Total de palavras: {numPalavras}")