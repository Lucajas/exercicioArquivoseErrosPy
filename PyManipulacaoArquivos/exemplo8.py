import math

numeros = [5, 3, -2, "abc", 7, 0]

for n in numeros:
    try:
        if not isinstance(n, int):
            raise TypeError("Não é número inteiro")

        if n < 0:
            raise ValueError("Número negativo")

        print(f"Fatorial de {n} = {math.factorial(n)}")

    except Exception as erro:
        print(f"Erro com valor '{n}': {erro}")