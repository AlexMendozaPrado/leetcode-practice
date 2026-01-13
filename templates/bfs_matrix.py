"""
BFS on Matrix Template
======================
Búsqueda en anchura en matriz 2D.
Time: O(m*n), Space: O(m*n)

Cuándo usar:
- Flood fill
- Shortest path en matriz
- Number of islands
- Rotting oranges
"""

from typing import List, Tuple
from collections import deque


def get_neighbors(coord: Tuple[int, int], num_rows: int, num_cols: int) -> List[Tuple[int, int]]:
    """
    Obtiene vecinos válidos en matriz (4 direcciones).
    """
    row, col = coord
    delta_row = [-1, 0, 1, 0]
    delta_col = [0, 1, 0, -1]
    res = []

    for i in range(4):
        neighbor_row = row + delta_row[i]
        neighbor_col = col + delta_col[i]

        if 0 <= neighbor_row < num_rows and 0 <= neighbor_col < num_cols:
            res.append((neighbor_row, neighbor_col))

    return res


def get_neighbors_8(coord: Tuple[int, int], num_rows: int, num_cols: int) -> List[Tuple[int, int]]:
    """
    Obtiene vecinos válidos en matriz (8 direcciones).
    """
    row, col = coord
    res = []

    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = row + dr, col + dc
            if 0 <= nr < num_rows and 0 <= nc < num_cols:
                res.append((nr, nc))

    return res


def bfs(starting_node: Tuple[int, int], grid: List[List[int]]):
    """
    BFS básico en matriz.
    """
    num_rows, num_cols = len(grid), len(grid[0])
    queue = deque([starting_node])
    visited = set([starting_node])

    while queue:
        node = queue.popleft()

        for neighbor in get_neighbors(node, num_rows, num_cols):
            if neighbor in visited:
                continue

            # Procesar el vecino si es necesario
            # if condition(grid, neighbor):
            queue.append(neighbor)
            visited.add(neighbor)


# Ejemplo: Number of Islands
def num_islands(grid: List[List[str]]) -> int:
    """
    Cuenta el número de islas (grupos conectados de '1').
    """
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def bfs(start_row, start_col):
        queue = deque([(start_row, start_col)])
        grid[start_row][start_col] = '0'  # Marcar como visitado

        while queue:
            row, col = queue.popleft()

            for nr, nc in get_neighbors((row, col), rows, cols):
                if grid[nr][nc] == '1':
                    grid[nr][nc] = '0'
                    queue.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                bfs(r, c)
                count += 1

    return count


# Ejemplo: Rotting Oranges
def oranges_rotting(grid: List[List[int]]) -> int:
    """
    Tiempo para que todas las naranjas se pudran.
    0 = vacío, 1 = fresca, 2 = podrida
    BFS multi-source (iniciar desde todas las podridas).
    """
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh_count = 0

    # Encontrar todas las naranjas podridas y contar frescas
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))  # (row, col, time)
            elif grid[r][c] == 1:
                fresh_count += 1

    if fresh_count == 0:
        return 0

    max_time = 0

    while queue:
        row, col, time = queue.popleft()
        max_time = max(max_time, time)

        for nr, nc in get_neighbors((row, col), rows, cols):
            if grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh_count -= 1
                queue.append((nr, nc, time + 1))

    return max_time if fresh_count == 0 else -1


# Ejemplo: Shortest Path to Get All Keys
def shortest_path_all_keys(grid: List[str]) -> int:
    """
    Encuentra el camino más corto para recolectar todas las llaves.
    '@' = inicio, 'a'-'f' = llaves, 'A'-'F' = cerraduras, '#' = pared
    """
    rows, cols = len(grid), len(grid[0])
    start = None
    all_keys = 0

    # Encontrar inicio y contar llaves
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '@':
                start = (r, c)
            elif 'a' <= grid[r][c] <= 'f':
                all_keys |= (1 << (ord(grid[r][c]) - ord('a')))

    # Estado: (row, col, keys_bitmask)
    queue = deque([(start[0], start[1], 0, 0)])  # (row, col, keys, steps)
    visited = set([(start[0], start[1], 0)])

    while queue:
        row, col, keys, steps = queue.popleft()

        if keys == all_keys:
            return steps

        for nr, nc in get_neighbors((row, col), rows, cols):
            cell = grid[nr][nc]
            new_keys = keys

            # Pared
            if cell == '#':
                continue

            # Cerradura sin llave
            if 'A' <= cell <= 'F':
                key_needed = 1 << (ord(cell) - ord('A'))
                if not (keys & key_needed):
                    continue

            # Llave
            if 'a' <= cell <= 'f':
                new_keys |= (1 << (ord(cell) - ord('a')))

            if (nr, nc, new_keys) not in visited:
                visited.add((nr, nc, new_keys))
                queue.append((nr, nc, new_keys, steps + 1))

    return -1


# Ejemplo: Walls and Gates
def walls_and_gates(rooms: List[List[int]]) -> None:
    """
    Llena cada celda vacía con la distancia al gate más cercano.
    -1 = pared, 0 = gate, INF = vacío
    BFS multi-source desde todos los gates.
    """
    if not rooms:
        return

    INF = 2147483647
    rows, cols = len(rooms), len(rooms[0])
    queue = deque()

    # Agregar todos los gates
    for r in range(rows):
        for c in range(cols):
            if rooms[r][c] == 0:
                queue.append((r, c))

    while queue:
        row, col = queue.popleft()
        dist = rooms[row][col]

        for nr, nc in get_neighbors((row, col), rows, cols):
            if rooms[nr][nc] == INF:
                rooms[nr][nc] = dist + 1
                queue.append((nr, nc))


# Ejemplo: 01 Matrix (distancia al 0 más cercano)
def update_matrix(mat: List[List[int]]) -> List[List[int]]:
    """
    Para cada celda, calcula la distancia al 0 más cercano.
    BFS multi-source desde todos los 0s.
    """
    rows, cols = len(mat), len(mat[0])
    result = [[float('inf')] * cols for _ in range(rows)]
    queue = deque()

    # Agregar todos los 0s
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                result[r][c] = 0
                queue.append((r, c))

    while queue:
        row, col = queue.popleft()

        for nr, nc in get_neighbors((row, col), rows, cols):
            if result[nr][nc] > result[row][col] + 1:
                result[nr][nc] = result[row][col] + 1
                queue.append((nr, nc))

    return result


# Ejemplo de uso
if __name__ == "__main__":
    # Number of Islands
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    print(f"Number of islands: {num_islands([row[:] for row in grid])}")

    # Rotting Oranges
    oranges = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
    print(f"\nTime to rot all oranges: {oranges_rotting([row[:] for row in oranges])}")

    # 01 Matrix
    mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]
    print(f"\nDistance to nearest 0:")
    for row in update_matrix(mat):
        print(row)
