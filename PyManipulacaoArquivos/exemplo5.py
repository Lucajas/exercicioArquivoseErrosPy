n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

soma = n1 + n2
subtracao = n1 - n2
multiplicacao = n1 * n2
divisao = n1 / n2 if n2 != 0 else "Indefinido (divisão por zero)"

with open("resultados.txt", "w") as f:
    f.write(f"Soma: {soma}\n")
    f.write(f"Subtração: {subtracao}\n")
    f.write(f"Multiplicação: {multiplicacao}\n")
    f.write(f"Divisão: {divisao}\n")

print("Resultados salvos no arquivo.")