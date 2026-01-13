"""
Binary Search Template
======================
Encuentra el primer índice donde la condición es True.
Time: O(log n), Space: O(1)

Cuándo usar:
- Array ordenado
- Buscar un valor específico
- Encontrar el primer/último elemento que cumple una condición
- Problemas de búsqueda en rango
"""

from typing import List


def binary_search(arr: List[int], target: int) -> int:
    """
    Encuentra el primer índice donde la condición es True.
    Retorna -1 si no se encuentra.
    """
    left, right = 0, len(arr) - 1
    first_true_index = -1

    while left <= right:
        mid = (left + right) // 2
        if feasible(arr, mid, target):  # Reemplazar con condición específica
            first_true_index = mid
            right = mid - 1  # Buscar más a la izquierda
        else:
            left = mid + 1

    return first_true_index


def feasible(arr: List[int], mid: int, target: int) -> bool:
    """Condición a verificar - personalizar según problema."""
    return arr[mid] >= target


# Variante: Binary Search clásico
def binary_search_classic(arr: List[int], target: int) -> int:
    """Busca exactamente el target. Retorna -1 si no existe."""
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Variante: Encontrar el límite izquierdo (primer elemento >= target)
def lower_bound(arr: List[int], target: int) -> int:
    """Retorna el índice del primer elemento >= target."""
    left, right = 0, len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


# Variante: Encontrar el límite derecho (primer elemento > target)
def upper_bound(arr: List[int], target: int) -> int:
    """Retorna el índice del primer elemento > target."""
    left, right = 0, len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid

    return left


# Ejemplo de uso
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print(f"Array: {arr}")
    print(f"Binary Search (target=5): {binary_search_classic(arr, 5)}")
    print(f"Lower Bound (target=5): {lower_bound(arr, 5)}")
    print(f"Upper Bound (target=5): {upper_bound(arr, 5)}")
