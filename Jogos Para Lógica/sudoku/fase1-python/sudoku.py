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

def verificar_vitoria(tabuleiro):
    for i in range(9):        
        for j in range(9):
            if tabuleiro[i][j] == 0:
                return False

    return True             

tabuleiro_inicial = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

tabuleiro = []

for linha in tabuleiro_inicial:
    tabuleiro.append(linha.copy())

exibir_tabuleiro(tabuleiro)

while True:
    continuar = input("Deseja continuar? (s/n)")
    if continuar == "s":
        exibir_tabuleiro(tabuleiro)
        try:
            linha = int(input("Qual a linha que deseja colocar o número?"))
            coluna = int(input("Qual a coluna que deseja colocar o número?"))
            numero = int(input("Qual o número que deseja colocar?"))

            linha = linha - 1
            coluna = coluna - 1
            if linha < 0 or linha > 8 or coluna < 0 or coluna > 8 or numero < 0 or numero > 9:
                print("Digite linha e coluna de 1 a 9, e número de 0 a 9!")
                continue

            if tabuleiro_inicial[linha][coluna] != 0: 
                print("Número pré definido")
            elif numero == 0:
                tabuleiro[linha][coluna] = 0
                print("Número apagado")
            elif jogada_valida(tabuleiro, linha, coluna, numero):
                print("Número colocado")
                tabuleiro[linha][coluna] = numero
            else:
                print("Jogada inválida")

            if verificar_vitoria(tabuleiro) == True:
                print("Parabéns! Você ganhou!!")
                exibir_tabuleiro(tabuleiro)
                break
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")
    elif continuar == 'n':
        break