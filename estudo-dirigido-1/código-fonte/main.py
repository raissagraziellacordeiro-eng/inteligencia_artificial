import time
import heapq
import random
from collections import deque

# REPRESENTAÇÃO DO PROBLEMA
def copiar(tabuleiro):
    return [linha[:] for linha in tabuleiro]

def objetivo(tabuleiro):
    return all(cel == 1 for linha in tabuleiro for cel in linha)

def tabuleiro_para_tupla(tab):
    return tuple(tuple(l) for l in tab)

# AÇÃO: CLICAR
def clicar(tabuleiro, i, j):
    n = len(tabuleiro)
    novo = copiar(tabuleiro)

    for x, y in [(i,j), (i-1,j), (i+1,j), (i,j-1), (i,j+1)]:
        if 0 <= x < n and 0 <= y < n:
            novo[x][y] = 1 - novo[x][y]

    return novo

# HEURÍSTICA
def heuristica(tabuleiro):
    return sum(cel == 0 for linha in tabuleiro for cel in linha)

# BFS (ÓTIMO)
def bfs(inicial):
    fila = deque([(inicial, [])])
    visitados = set()

    while fila:
        estado, caminho = fila.popleft()
        t = tabuleiro_para_tupla(estado)

        if t in visitados:
            continue
        visitados.add(t)

        if objetivo(estado):
            return caminho

        n = len(estado)
        for i in range(n):
            for j in range(n):
                novo = clicar(estado, i, j)
                fila.append((novo, caminho + [(i, j)]))

    return None

# DFS
def dfs(inicial, limite=20):
    pilha = [(inicial, [])]
    visitados = set()

    while pilha:
        estado, caminho = pilha.pop()
        t = tabuleiro_para_tupla(estado)

        if t in visitados:
            continue
        visitados.add(t)

        if objetivo(estado):
            return caminho

        if len(caminho) >= limite:
            continue

        n = len(estado)
        for i in range(n):
            for j in range(n):
                novo = clicar(estado, i, j)
                pilha.append((novo, caminho + [(i, j)]))

    return None

# GREEDY
def greedy(inicial):
    atual = inicial
    caminho = []
    visitados = set()

    while True:
        if objetivo(atual):
            return caminho

        visitados.add(tabuleiro_para_tupla(atual))

        melhor = None
        melhor_h = float('inf')

        n = len(atual)
        for i in range(n):
            for j in range(n):
                novo = clicar(atual, i, j)
                h = heuristica(novo)

                if tabuleiro_para_tupla(novo) not in visitados and h < melhor_h:
                    melhor = (novo, (i, j))
                    melhor_h = h

        if melhor is None:
            return None

        atual, mov = melhor
        caminho.append(mov)

# A*
def a_estrela(inicial):
    heap = []
    heapq.heappush(heap, (heuristica(inicial), 0, inicial, []))
    visitados = set()

    while heap:
        f, g, estado, caminho = heapq.heappop(heap)
        t = tabuleiro_para_tupla(estado)

        if t in visitados:
            continue
        visitados.add(t)

        if objetivo(estado):
            return caminho

        n = len(estado)
        for i in range(n):
            for j in range(n):
                novo = clicar(estado, i, j)
                novo_g = g + 1
                novo_f = novo_g + heuristica(novo)

                heapq.heappush(heap, (novo_f, novo_g, novo, caminho + [(i, j)]))

    return None

# HILL CLIMBING
def hill_climbing(inicial, max_iter=1000):
    atual = inicial
    caminho = []

    for _ in range(max_iter):
        if objetivo(atual):
            return caminho

        h_atual = heuristica(atual)

        melhor = None
        melhor_h = h_atual

        n = len(atual)
        for i in range(n):
            for j in range(n):
                novo = clicar(atual, i, j)
                h = heuristica(novo)

                if h < melhor_h:
                    melhor = (novo, (i, j))
                    melhor_h = h

        if melhor is None:
            return None

        atual, mov = melhor
        caminho.append(mov)

    return None

# GERAR TABULEIRO ALEATÓRIO
def gerar_tabuleiro(n):
    return [[random.randint(0,1) for _ in range(n)] for _ in range(n)]

# TESTES
def testar_algoritmo(nome, func, tabuleiro):
    print(f"\n--- {nome} ---")
    inicio = time.time()

    resultado = func(copiar(tabuleiro))

    fim = time.time()

    print("Tempo:", round(fim - inicio, 4), "s")
    print("Solução:", resultado)
    print("Passos:", len(resultado) if resultado else "Falhou")

# MAIN
if _name_ == "_main_":
    n = 3  # ALTERE AQUI: 2, 3, 5, 7...

    tabuleiro = gerar_tabuleiro(n)

    print("Tabuleiro inicial:")
    for linha in tabuleiro:
        print(linha)

    testar_algoritmo("BFS", bfs, tabuleiro)
    testar_algoritmo("DFS", dfs, tabuleiro)
    testar_algoritmo("Greedy", greedy, tabuleiro)
    testar_algoritmo("A*", a_estrela, tabuleiro)
    testar_algoritmo("Hill Climbing", hill_climbing, tabuleiro)
