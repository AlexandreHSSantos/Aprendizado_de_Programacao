def exibir_tabuleiro(tabuleiro):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("+-----+-------+------+")   

        for j in range(9):
            valor = tabuleiro[i][j]
            if j % 3 == 0 and j != 0:
                print("|", end = " ")
                    
            if valor == 0:
                print(".", end = " ")
            else:
                print(valor, end = " ")
                    
                    
        print()

tabuleiro = []

for i in range(9):
    numeros = [0] * 9
    tabuleiro.append(numeros)

exibir_tabuleiro(tabuleiro)