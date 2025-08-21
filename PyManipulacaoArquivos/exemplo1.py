with open('texto.txt','w') as texto:
    for i in range (1, 11):
        tabuada = f"\n 9 x {i} = {9 * i}"
        texto.write(tabuada)
    print("Tabuada inserida com sucesso")