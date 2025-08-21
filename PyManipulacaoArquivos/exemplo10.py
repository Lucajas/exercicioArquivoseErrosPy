def validar_nome(nome):
    return nome.replace(" ", "").isalpha() and len(nome.strip().split()) >= 2

try:
    nome = input("Digite seu nome completo: ").strip()

    if not validar_nome(nome):
        raise ValueError("Nome inválido. Digite nome e sobrenome usando apenas letras.")

    nome_formatado = nome.title()

    with open("texto.txt", "w") as arquivo:
        arquivo.write(nome_formatado)

    print(f"Nome salvo com sucesso!")

except ValueError as ve:
    print("Erro:", ve)

except FileNotFoundError:
    print("O arquivo não foi encontrado.")
