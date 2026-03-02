import random

def fromCodeToMap(codigo, ilha):
    for x in range(10):
        ilha.append([])
        for y in range(10):
            ilha[x].append(0)

    partes = codigo.split(";")
    for item in partes:
        pedacos = item.split()
        if len(pedacos) == 3:
            lin = int(pedacos[0])
            col = int(pedacos[1])
            val = int(pedacos[2])
            ilha[lin][col] = val
    return ilha

def printMap(tabuleiro):
    print("\nMatriz com custo de cada terreno\n")
    for lin in range(10):
        for col in range(10):
            print(tabuleiro[lin][col], end=" ")
        print()

def showWalkedPath(tab, custo, passos):
    print(f"\n--- Situação após {passos} passos ---")
    for lin in range(10):
        for col in range(10):
            print(tab[lin][col], end=" ")
        print()
    print(f"Custo acumulado: {custo}\n")

def caminhoFixo(tab):
    trajeto = "010101010101010101"
    lin, col = 9, 0
    
    custo = tab[lin][col]
    tab[lin][col] = 0
    passo = 0 

    for mov in trajeto: 
        passo += 1 
        if mov == "0" and col < 9:
            col += 1
        elif mov == "1" and lin > 0:
            lin -= 1

        custo += tab[lin][col]
        tab[lin][col] = 0

        if passo % 5 == 0:
            showWalkedPath(tab, custo, passo)

    print(f"\nCaminhada Fixa: {trajeto}")
    print(f"Custo Total Fixa: {custo}")

def caminhoRandom(tab):
    lin, col = 9, 0
    
    custo = tab[lin][col]
    tab[lin][col] = 0

    escolhas = []

    for _ in range(18):
        escolhas.append(random.randint(0, 1))

    for mov in escolhas:
        if mov == 0 and col < 9:
            col += 1
        elif mov == 1 and lin > 0:
            lin -= 1

        custo += tab[lin][col]
        tab[lin][col] = 0

    print(f"\nCaminhada Aleatória: {escolhas}")
    print(f"Custo total aleatório: {custo}")

def gulosa(tab):
    lin, col = 9, 0
    
    custo = 0
    trajeto = []
    passos = 0
    
    custo += tab[lin][col]
    tab[lin][col] = 0

    while lin != 0 or col != 9:
        
        custo_cima = tab[lin-1][col] if lin > 0 else float('inf')
        custo_frente = tab[lin][col+1] if col < 9 else float('inf')
        
        if custo_frente <= custo_cima:
            col += 1
            trajeto.append(0)
        else:
            lin -= 1
            trajeto.append(1)

        custo += tab[lin][col]
        tab[lin][col] = 0
        passos += 1

        if passos % 5 == 0:
            showWalkedPath(tab, custo, passos)

    showWalkedPath(tab, custo, passos)

    print(f"\nCaminhada Gulosa: {''.join(map(str, trajeto))}")
    print(f"Custo Total Gulosa: {custo}")




# PROGRAMA PRINCIPAL

ilha = []
entrada = "0 0 25; 0 1 1; 0 2 8; 0 3 25; 0 4 1; 0 5 25; 0 6 3; 0 7 3; 0 8 25; 0 9 25; 1 0 3; 1 1 25; 1 2 1; 1 3 3; 1 4 25; 1 5 25; 1 6 1; 1 7 1; 1 8 1; 1 9 25; 2 0 1; 2 1 8; 2 2 8; 2 3 8; 2 4 8; 2 5 25; 2 6 3; 2 7 25; 2 8 8; 2 9 3; 3 0 8; 3 1 8; 3 2 8; 3 3 1; 3 4 8; 3 5 8; 3 6 3; 3 7 3; 3 8 8; 3 9 3; 4 0 1; 4 1 8; 4 2 8; 4 3 1; 4 4 1; 4 5 3; 4 6 1; 4 7 8; 4 8 1; 4 9 1; 5 0 25; 5 1 8; 5 2 1; 5 3 8; 5 4 1; 5 5 1; 5 6 3; 5 7 25; 5 8 1; 5 9 25; 6 0 3; 6 1 8; 6 2 3; 6 3 1; 6 4 8; 6 5 1; 6 6 8; 6 7 3; 6 8 8; 6 9 8; 7 0 3; 7 1 3; 7 2 1; 7 3 8; 7 4 1; 7 5 3; 7 6 1; 7 7 3; 7 8 1; 7 9 25; 8 0 1; 8 1 3; 8 2 1; 8 3 8; 8 4 3; 8 5 3; 8 6 8; 8 7 1; 8 8 1; 8 9 25; 9 0 1; 9 1 1; 9 2 8; 9 3 8; 9 4 8; 9 5 1; 9 6 8; 9 7 8; 9 8 1; 9 9 8;"

ilha_inicial = fromCodeToMap(entrada, ilha)
printMap(ilha_inicial)

tabFixo = [linha[:] for linha in ilha_inicial]
caminhoFixo(tabFixo)

for t in range(1, 11):
    tabRand = [linha[:] for linha in ilha_inicial]
    print(f"\n--- Caminhada Aleatória {t} ---")
    caminhoRandom(tabRand)

tabGulosa = [linha[:] for linha in ilha_inicial]
gulosa(tabGulosa)