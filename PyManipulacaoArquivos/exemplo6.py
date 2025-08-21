try:
    nome = input("Digite seu nome: ")

    if not nome.replace(" ", "").isalpha():
        raise ValueError("Nome inválido. Digite apenas letras.")

    print(f"Nome válido: {nome}")

except ValueError as e:
    print(e)