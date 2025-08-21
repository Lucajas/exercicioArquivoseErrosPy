name = input("Insira o seu nome: ")
nota1 = int(input("Insira a nota da primeira prova: "))
nota2 = int(input("Insira a nota da segunda prova: "))

media = (nota1 + nota2)/2 

result = True

if media <6:
    result = False

texto = open("texto.txt","w")

if result is False:
    texto.write("Reprovado")
if not result is False:
    texto.write("Aprovado")

texto.write(f"Nota Final: {media}")
print("\nDados inseridos com sucesso!")