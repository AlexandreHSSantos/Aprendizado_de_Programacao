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

def jogada_valida(tabuleiro, linha, coluna, numero):
    #1. Checa a LINHA (linha fica fixa, coluna j anda de 0 até 8)
    for j in range(9):
        if tabuleiro[linha][j] == numero:
            return False
    #2. Checa a COLUNA (coluna fica fixa, linha i anda de 0 até 8)
    for i in range(9):
        if tabuleiro[i][coluna] == numero:
            return False
    #3. Checa o QUADRANTE 3x3
    inicio_linha = (linha // 3) * 3
    inicio_coluna = (coluna // 3) * 3

    for i in range(inicio_linha, inicio_linha + 3):
        for j in range(inicio_coluna, inicio_coluna + 3):
            if tabuleiro[i][j] == numero:
                return False

    return True                


tabuleiro = []

for i in range(9):
    numeros = [0] * 9
    tabuleiro.append(numeros)

tabuleiro[0][0] = 5
exibir_tabuleiro(tabuleiro)

print("Mesma linha:", jogada_valida(tabuleiro, 0, 5, 5))     # deve dar False
print("Mesmo quadrante:", jogada_valida(tabuleiro, 1, 1, 5)) # deve dar False
print("Lugar livre:", jogada_valida(tabuleiro, 4, 4, 5))     # deve dar True