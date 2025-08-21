from datetime import datetime

name = input("Insira seu nome: ")
rg = input("Insira seu RG: ")
cpf= input("insira seu CPF: ")
anoNasc = input("Insira o seu ano de nascimento: ")
anoNasc = int(anoNasc)

datetime = datetime.now()
datetimeAno = datetime.year
anoAtual = int(datetimeAno)

idade = anoAtual - anoNasc

with open('texto.txt','w') as texto:
    dados = f"Nome: {name}\nRG: {rg}\nCPF: {cpf}\nIdade: {idade}"
    texto.write(dados)
    print("Dados inseridos com Sucesso!")