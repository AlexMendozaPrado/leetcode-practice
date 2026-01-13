"""
Backtracking - Aggregation Template
===================================
Backtracking con agregación (contar, sumar, encontrar óptimo).
Time: O(2^n) o O(n!), Space: O(n)

Cuándo usar:
- Contar combinaciones/permutaciones válidas
- Encontrar el mejor resultado
- Problemas donde no necesitamos todas las soluciones, solo el resultado agregado
"""

from typing import List


def dfs_count(start_index: int, state) -> int:
    """
    Template para contar soluciones válidas.
    """
    # Base case: condición de hoja
    if is_leaf(start_index, state):
        return 1  # Contar esta solución

    total = 0

    for edge in get_edges(start_index, state):
        # Poda
        if not is_valid(edge, state):
            continue

        # Actualizar estado
        update_state(state, edge)

        # Recursión
        total += dfs_count(start_index + 1, state)

        # Revertir estado (backtrack)
        revert_state(state, edge)

    return total


def is_leaf(index: int, state) -> bool:
    """Condición de hoja."""
    pass


def get_edges(index: int, state) -> list:
    """Genera opciones desde el estado actual."""
    pass


def is_valid(edge, state) -> bool:
    """Condición de poda."""
    return True


def update_state(state, edge):
    """Actualiza el estado."""
    pass


def revert_state(state, edge):
    """Revierte el estado."""
    pass


# Ejemplo: N-Queens (contar soluciones)
def total_n_queens(n: int) -> int:
    """
    Cuenta el número de formas de colocar n reinas en tablero n×n.
    """
    def dfs(row, cols, diag1, diag2):
        if row == n:
            return 1

        count = 0
        for col in range(n):
            d1 = row - col
            d2 = row + col

            if col in cols or d1 in diag1 or d2 in diag2:
                continue

            cols.add(col)
            diag1.add(d1)
            diag2.add(d2)

            count += dfs(row + 1, cols, diag1, diag2)

            cols.remove(col)
            diag1.remove(d1)
            diag2.remove(d2)

        return count

    return dfs(0, set(), set(), set())


# Ejemplo: N-Queens (encontrar todas las soluciones)
def solve_n_queens(n: int) -> List[List[str]]:
    """
    Encuentra todas las formas de colocar n reinas.
    """
    result = []

    def dfs(row, cols, diag1, diag2, board):
        if row == n:
            result.append([''.join(row) for row in board])
            return

        for col in range(n):
            d1 = row - col
            d2 = row + col

            if col in cols or d1 in diag1 or d2 in diag2:
                continue

            cols.add(col)
            diag1.add(d1)
            diag2.add(d2)
            board[row][col] = 'Q'

            dfs(row + 1, cols, diag1, diag2, board)

            board[row][col] = '.'
            cols.remove(col)
            diag1.remove(d1)
            diag2.remove(d2)

    board = [['.' for _ in range(n)] for _ in range(n)]
    dfs(0, set(), set(), set(), board)
    return result


# Ejemplo: Word Search
def exist(board: List[List[str]], word: str) -> bool:
    """
    Verifica si la palabra existe en el tablero.
    """
    rows, cols = len(board), len(board[0])

    def dfs(r, c, idx):
        if idx == len(word):
            return True

        if (r < 0 or r >= rows or c < 0 or c >= cols or
            board[r][c] != word[idx]):
            return False

        # Marcar como visitado temporalmente
        temp = board[r][c]
        board[r][c] = '#'

        # Explorar 4 direcciones
        found = (dfs(r + 1, c, idx + 1) or
                 dfs(r - 1, c, idx + 1) or
                 dfs(r, c + 1, idx + 1) or
                 dfs(r, c - 1, idx + 1))

        # Backtrack
        board[r][c] = temp

        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True

    return False


# Ejemplo: Sudoku Solver
def solve_sudoku(board: List[List[str]]) -> None:
    """
    Resuelve el Sudoku in-place.
    """
    def is_valid_placement(row, col, num):
        # Verificar fila
        if num in board[row]:
            return False

        # Verificar columna
        for r in range(9):
            if board[r][col] == num:
                return False

        # Verificar caja 3x3
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if board[r][c] == num:
                    return False

        return True

    def solve():
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    for num in '123456789':
                        if is_valid_placement(r, c, num):
                            board[r][c] = num
                            if solve():
                                return True
                            board[r][c] = '.'  # Backtrack
                    return False  # No hay número válido
        return True  # Todas las celdas llenas

    solve()


# Ejemplo: Generate Parentheses
def generate_parenthesis(n: int) -> List[str]:
    """
    Genera todas las combinaciones válidas de n pares de paréntesis.
    """
    result = []

    def dfs(open_count, close_count, path):
        if len(path) == 2 * n:
            result.append(path)
            return

        if open_count < n:
            dfs(open_count + 1, close_count, path + '(')

        if close_count < open_count:
            dfs(open_count, close_count + 1, path + ')')

    dfs(0, 0, '')
    return result


# Ejemplo: Letter Combinations of Phone Number
def letter_combinations(digits: str) -> List[str]:
    """
    Genera todas las combinaciones de letras para los dígitos.
    """
    if not digits:
        return []

    phone = {
        '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }
    result = []

    def dfs(idx, path):
        if idx == len(digits):
            result.append(path)
            return

        for letter in phone[digits[idx]]:
            dfs(idx + 1, path + letter)

    dfs(0, '')
    return result


# Ejemplo: Partition to K Equal Sum Subsets
def can_partition_k_subsets(nums: List[int], k: int) -> bool:
    """
    Verifica si nums puede particionarse en k subsets de igual suma.
    """
    total = sum(nums)
    if total % k != 0:
        return False

    target = total // k
    nums.sort(reverse=True)

    if nums[0] > target:
        return False

    buckets = [0] * k

    def dfs(idx):
        if idx == len(nums):
            return all(b == target for b in buckets)

        seen = set()  # Evitar probar el mismo valor de bucket
        for i in range(k):
            if buckets[i] in seen:
                continue
            if buckets[i] + nums[idx] <= target:
                seen.add(buckets[i])
                buckets[i] += nums[idx]
                if dfs(idx + 1):
                    return True
                buckets[i] -= nums[idx]

        return False

    return dfs(0)


# Ejemplo de uso
if __name__ == "__main__":
    # N-Queens
    n = 4
    print(f"N-Queens (n={n}): {total_n_queens(n)} solutions")
    print(f"Solutions: {solve_n_queens(n)}")

    # Generate Parentheses
    print(f"\nGenerate Parentheses (n=3): {generate_parenthesis(3)}")

    # Letter Combinations
    print(f"\nLetter Combinations ('23'): {letter_combinations('23')}")

    # Word Search
    board = [['A', 'B', 'C', 'E'],
             ['S', 'F', 'C', 'S'],
             ['A', 'D', 'E', 'E']]
    print(f"\nWord 'ABCCED' exists: {exist([row[:] for row in board], 'ABCCED')}")
