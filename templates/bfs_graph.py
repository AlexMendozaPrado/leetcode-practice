"""
BFS on Graph Template
=====================
Búsqueda en anchura en grafo con tracking de visitados.
Time: O(V + E), Space: O(V)

Cuándo usar:
- Camino más corto en grafo sin pesos
- Nivel/distancia desde un nodo origen
- Encontrar todos los nodos a cierta distancia
"""

from typing import List, Dict, Set
from collections import deque, defaultdict


def bfs(start, graph: Dict) -> Set:
    """
    BFS básico en grafo.
    Retorna conjunto de nodos visitados.
    """
    visited = set([start])
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited


def bfs_shortest_path(start, end, graph: Dict) -> int:
    """
    Encuentra el camino más corto de start a end.
    Retorna -1 si no hay camino.
    """
    if start == end:
        return 0

    visited = set([start])
    queue = deque([(start, 0)])  # (nodo, distancia)

    while queue:
        node, dist = queue.popleft()

        for neighbor in graph.get(node, []):
            if neighbor == end:
                return dist + 1

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))

    return -1


# Ejemplo: Word Ladder
def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    """
    Encuentra la secuencia más corta de transformaciones de begin a end.
    Cada transformación cambia una letra.
    """
    word_set = set(word_list)
    if end_word not in word_set:
        return 0

    queue = deque([(begin_word, 1)])
    visited = set([begin_word])

    while queue:
        word, length = queue.popleft()

        if word == end_word:
            return length

        # Probar cambiar cada letra
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]

                if new_word in word_set and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))

    return 0


# Ejemplo: Open the Lock
def open_lock(deadends: List[str], target: str) -> int:
    """
    Encuentra el mínimo de movimientos para abrir el candado.
    Cada movimiento gira una rueda +1 o -1.
    """
    dead_set = set(deadends)
    if "0000" in dead_set:
        return -1

    queue = deque([("0000", 0)])
    visited = set(["0000"])

    while queue:
        combo, moves = queue.popleft()

        if combo == target:
            return moves

        # Generar siguientes estados (8 posibles)
        for i in range(4):
            digit = int(combo[i])
            for d in [-1, 1]:
                new_digit = (digit + d) % 10
                new_combo = combo[:i] + str(new_digit) + combo[i+1:]

                if new_combo not in visited and new_combo not in dead_set:
                    visited.add(new_combo)
                    queue.append((new_combo, moves + 1))

    return -1


# Ejemplo: Minimum Knight Moves
def min_knight_moves(x: int, y: int) -> int:
    """
    Mínimo de movimientos de caballo de (0,0) a (x,y).
    """
    # Por simetría, trabajamos solo con valores absolutos
    x, y = abs(x), abs(y)

    queue = deque([(0, 0, 0)])  # (x, y, moves)
    visited = set([(0, 0)])

    # Movimientos del caballo
    moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
             (1, -2), (1, 2), (2, -1), (2, 1)]

    while queue:
        curr_x, curr_y, steps = queue.popleft()

        if curr_x == x and curr_y == y:
            return steps

        for dx, dy in moves:
            nx, ny = curr_x + dx, curr_y + dy

            # Limitamos búsqueda para evitar explorar infinitamente
            if (nx, ny) not in visited and -2 <= nx <= x + 2 and -2 <= ny <= y + 2:
                visited.add((nx, ny))
                queue.append((nx, ny, steps + 1))

    return -1


# Ejemplo: Shortest Path in Binary Matrix
def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    """
    Camino más corto de (0,0) a (n-1,n-1) en matriz binaria.
    Solo se puede mover por celdas con valor 0.
    Movimientos: 8 direcciones.
    """
    n = len(grid)
    if grid[0][0] != 0 or grid[n-1][n-1] != 0:
        return -1

    # 8 direcciones
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1),
                  (0,1), (1,-1), (1,0), (1,1)]

    queue = deque([(0, 0, 1)])  # (row, col, path_length)
    visited = set([(0, 0)])

    while queue:
        row, col, length = queue.popleft()

        if row == n - 1 and col == n - 1:
            return length

        for dr, dc in directions:
            nr, nc = row + dr, col + dc

            if (0 <= nr < n and 0 <= nc < n and
                grid[nr][nc] == 0 and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc, length + 1))

    return -1


# Ejemplo: Bipartite Check
def is_bipartite(graph: List[List[int]]) -> bool:
    """
    Verifica si el grafo es bipartito (2-coloreable).
    """
    n = len(graph)
    color = [-1] * n

    for start in range(n):
        if color[start] != -1:
            continue

        queue = deque([start])
        color[start] = 0

        while queue:
            node = queue.popleft()

            for neighbor in graph[node]:
                if color[neighbor] == -1:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False

    return True


# Ejemplo de uso
if __name__ == "__main__":
    # Word Ladder
    begin = "hit"
    end = "cog"
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    print(f"Word ladder from '{begin}' to '{end}': {ladder_length(begin, end, words)}")

    # Open Lock
    deadends = ["0201", "0101", "0102", "1212", "2002"]
    target = "0202"
    print(f"\nOpen lock to '{target}': {open_lock(deadends, target)} moves")

    # Binary Matrix
    grid = [[0, 1], [1, 0]]
    print(f"\nShortest path in binary matrix: {shortest_path_binary_matrix(grid)}")

    # Bipartite Check
    graph = [[1, 3], [0, 2], [1, 3], [0, 2]]
    print(f"\nIs bipartite: {is_bipartite(graph)}")
