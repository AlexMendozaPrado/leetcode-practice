"""
Two Pointers - Opposite Direction Template
==========================================
Dos punteros moviéndose en direcciones opuestas.
Time: O(n), Space: O(1)

Cuándo usar:
- Array ordenado
- Buscar pares que cumplan condición (ej: suma = target)
- Problemas de palíndromos
- Container with Most Water
"""

from typing import List


def two_pointers_opposite(arr: List[int]) -> any:
    """
    Dos punteros moviéndose en direcciones opuestas.
    Personalizar la lógica según el problema.
    """
    left, right = 0, len(arr) - 1
    result = None  # Inicializar según el problema

    while left < right:
        # Procesar elementos actuales
        current = process(arr[left], arr[right])

        # Actualizar resultado si es necesario
        result = update_result(result, current)

        # Actualizar punteros según condición
        if should_move_left(arr[left], arr[right]):
            left += 1
        else:
            right -= 1

    return result


def process(left_val, right_val):
    """Procesa los valores actuales."""
    pass


def update_result(result, current):
    """Actualiza el resultado."""
    pass


def should_move_left(left_val, right_val) -> bool:
    """Determina si mover el puntero izquierdo."""
    pass


# Ejemplo: Two Sum II (array ordenado)
def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    """
    Encuentra dos números que sumen target en array ordenado.
    Retorna índices 1-indexed.
    """
    left, right = 0, len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return []


# Ejemplo: Valid Palindrome
def is_palindrome(s: str) -> bool:
    """Verifica si una string es palíndromo (ignorando no-alfanuméricos)."""
    left, right = 0, len(s) - 1

    while left < right:
        # Saltar caracteres no alfanuméricos
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


# Ejemplo: Container With Most Water
def max_area(height: List[int]) -> int:
    """Encuentra el área máxima de agua que puede contener."""
    left, right = 0, len(height) - 1
    max_water = 0

    while left < right:
        width = right - left
        h = min(height[left], height[right])
        max_water = max(max_water, width * h)

        # Mover el puntero con altura menor
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water


# Ejemplo de uso
if __name__ == "__main__":
    # Two Sum
    numbers = [2, 7, 11, 15]
    print(f"Two Sum (target=9): {two_sum_sorted(numbers, 9)}")

    # Palindrome
    print(f"Is 'A man, a plan, a canal: Panama' palindrome? {is_palindrome('A man, a plan, a canal: Panama')}")

    # Max Area
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    print(f"Max water area: {max_area(height)}")
