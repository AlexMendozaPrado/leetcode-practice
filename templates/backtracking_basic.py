"""
Backtracking - Basic Template
=============================
Genera todas las combinaciones/permutaciones válidas.
Time: O(k * 2^n) o O(k * n!), Space: O(n)

Cuándo usar:
- Generar todas las combinaciones
- Generar todas las permutaciones
- Generar todos los subsets
- Problemas de "elegir o no elegir"
"""

from typing import List


def backtrack_combinations(nums: List[int]) -> List[List[int]]:
    """
    Template para generar combinaciones.
    """
    ans = []

    def dfs(start_index: int, path: List[int]):
        # Condición de terminación (opcional según problema)
        if is_leaf(start_index, path):
            ans.append(path[:])  # Añadir COPIA del path
            return

        for i in range(start_index, len(nums)):
            # Poda opcional
            if not is_valid(nums[i], path):
                continue

            path.append(nums[i])
            dfs(i + 1, path)  # i+1 para combinaciones, i para permitir repetición
            path.pop()  # Backtrack

    dfs(0, [])
    return ans


def is_leaf(index: int, path: List[int]) -> bool:
    """Condición para considerar el path como resultado."""
    pass


def is_valid(element, path: List[int]) -> bool:
    """Condición de poda."""
    return True


# Ejemplo: Subsets (todos los subconjuntos)
def subsets(nums: List[int]) -> List[List[int]]:
    """
    Genera todos los subconjuntos de nums.
    """
    result = []

    def dfs(start, path):
        result.append(path[:])  # Cada path es un subset válido

        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1, path)
            path.pop()

    dfs(0, [])
    return result


# Ejemplo: Subsets II (con duplicados)
def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """
    Genera todos los subconjuntos únicos de nums (puede tener duplicados).
    """
    nums.sort()  # Importante: ordenar para detectar duplicados
    result = []

    def dfs(start, path):
        result.append(path[:])

        for i in range(start, len(nums)):
            # Saltar duplicados
            if i > start and nums[i] == nums[i - 1]:
                continue

            path.append(nums[i])
            dfs(i + 1, path)
            path.pop()

    dfs(0, [])
    return result


# Ejemplo: Combinations (C(n,k))
def combine(n: int, k: int) -> List[List[int]]:
    """
    Genera todas las combinaciones de k números de 1 a n.
    """
    result = []

    def dfs(start, path):
        if len(path) == k:
            result.append(path[:])
            return

        # Poda: no continuar si no podemos alcanzar k elementos
        need = k - len(path)
        available = n - start + 1
        if available < need:
            return

        for i in range(start, n + 1):
            path.append(i)
            dfs(i + 1, path)
            path.pop()

    dfs(1, [])
    return result


# Ejemplo: Combination Sum (suma target, elementos pueden repetirse)
def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """
    Encuentra todas las combinaciones que suman target.
    Cada número puede usarse múltiples veces.
    """
    result = []

    def dfs(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return

        if remaining < 0:
            return

        for i in range(start, len(candidates)):
            path.append(candidates[i])
            dfs(i, path, remaining - candidates[i])  # i (no i+1) permite repetición
            path.pop()

    dfs(0, [], target)
    return result


# Ejemplo: Combination Sum II (sin repetición, candidatos pueden tener duplicados)
def combination_sum2(candidates: List[int], target: int) -> List[List[int]]:
    """
    Encuentra todas las combinaciones únicas que suman target.
    Cada número solo puede usarse una vez.
    """
    candidates.sort()
    result = []

    def dfs(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return

        if remaining < 0:
            return

        for i in range(start, len(candidates)):
            # Saltar duplicados
            if i > start and candidates[i] == candidates[i - 1]:
                continue

            # Poda: si el número es mayor que remaining, terminar
            if candidates[i] > remaining:
                break

            path.append(candidates[i])
            dfs(i + 1, path, remaining - candidates[i])
            path.pop()

    dfs(0, [], target)
    return result


# Ejemplo: Permutations
def permute(nums: List[int]) -> List[List[int]]:
    """
    Genera todas las permutaciones de nums.
    """
    result = []

    def dfs(path, remaining):
        if not remaining:
            result.append(path[:])
            return

        for i in range(len(remaining)):
            path.append(remaining[i])
            dfs(path, remaining[:i] + remaining[i+1:])
            path.pop()

    dfs([], nums)
    return result


# Ejemplo: Permutations (usando swap, más eficiente)
def permute_swap(nums: List[int]) -> List[List[int]]:
    """
    Genera todas las permutaciones usando swap in-place.
    """
    result = []

    def dfs(start):
        if start == len(nums):
            result.append(nums[:])
            return

        for i in range(start, len(nums)):
            nums[start], nums[i] = nums[i], nums[start]
            dfs(start + 1)
            nums[start], nums[i] = nums[i], nums[start]  # Backtrack

    dfs(0)
    return result


# Ejemplo: Permutations II (con duplicados)
def permute_unique(nums: List[int]) -> List[List[int]]:
    """
    Genera todas las permutaciones únicas de nums (puede tener duplicados).
    """
    nums.sort()
    result = []
    used = [False] * len(nums)

    def dfs(path):
        if len(path) == len(nums):
            result.append(path[:])
            return

        for i in range(len(nums)):
            if used[i]:
                continue

            # Saltar duplicados: si el anterior igual no fue usado, saltar
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue

            used[i] = True
            path.append(nums[i])
            dfs(path)
            path.pop()
            used[i] = False

    dfs([])
    return result


# Ejemplo de uso
if __name__ == "__main__":
    nums = [1, 2, 3]

    print(f"Array: {nums}")
    print(f"\nSubsets: {subsets(nums)}")
    print(f"Combinations C(3,2): {combine(3, 2)}")
    print(f"Permutations: {permute(nums)}")

    # Combination Sum
    candidates = [2, 3, 6, 7]
    target = 7
    print(f"\nCandidates: {candidates}, target={target}")
    print(f"Combination Sum: {combination_sum(candidates, target)}")

    # With duplicates
    nums_dup = [1, 2, 2]
    print(f"\nArray with dups: {nums_dup}")
    print(f"Subsets (unique): {subsets_with_dup(nums_dup)}")
    print(f"Permutations (unique): {permute_unique(nums_dup)}")
