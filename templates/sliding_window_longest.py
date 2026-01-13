"""
Sliding Window - Flexible Longest Template
==========================================
Ventana deslizante flexible - encontrar la más larga válida.
Time: O(n), Space: O(k)

Cuándo usar:
- Encontrar el subarray/substring más largo que cumple una condición
- Longest Substring Without Repeating Characters
- Longest Subarray with at most K distinct elements
"""

from typing import List
from collections import defaultdict


def sliding_window_flexible_longest(arr: List[int]) -> int:
    """
    Ventana deslizante flexible - encontrar la más larga válida.
    Patrón: expandir siempre, contraer cuando es inválida.
    """
    # Inicializar estado de ventana
    window = defaultdict(int)  # O la estructura que necesites
    ans = 0
    left = 0

    for right in range(len(arr)):
        # Agregar elemento derecho a la ventana
        window[arr[right]] += 1

        # Contraer mientras la ventana sea inválida
        while invalid(window):
            # Remover elemento izquierdo de la ventana
            window[arr[left]] -= 1
            if window[arr[left]] == 0:
                del window[arr[left]]
            left += 1

        # La ventana es válida aquí - actualizar respuesta
        ans = max(ans, right - left + 1)

    return ans


def invalid(window) -> bool:
    """Condición de invalidez - personalizar según problema."""
    pass


# Ejemplo: Longest Substring Without Repeating Characters
def length_of_longest_substring(s: str) -> int:
    """
    Encuentra la longitud del substring más largo sin caracteres repetidos.
    """
    char_index = {}  # Último índice de cada carácter
    max_len = 0
    left = 0

    for right, char in enumerate(s):
        # Si el carácter ya está en la ventana, mover left
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1

        char_index[char] = right
        max_len = max(max_len, right - left + 1)

    return max_len


# Ejemplo: Longest Substring with At Most K Distinct Characters
def longest_substring_k_distinct(s: str, k: int) -> int:
    """
    Encuentra el substring más largo con máximo k caracteres distintos.
    """
    if k == 0:
        return 0

    char_count = defaultdict(int)
    max_len = 0
    left = 0

    for right, char in enumerate(s):
        char_count[char] += 1

        # Contraer mientras tengamos más de k caracteres distintos
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1

        max_len = max(max_len, right - left + 1)

    return max_len


# Ejemplo: Max Consecutive Ones III (flip at most k 0s)
def longest_ones(nums: List[int], k: int) -> int:
    """
    Máximo de 1s consecutivos si podemos voltear k ceros.
    """
    zeros = 0
    max_len = 0
    left = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1

        # Contraer mientras tengamos más de k ceros
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1

        max_len = max(max_len, right - left + 1)

    return max_len


# Ejemplo: Longest Repeating Character Replacement
def character_replacement(s: str, k: int) -> int:
    """
    Substring más largo con el mismo carácter (podemos reemplazar k caracteres).
    """
    char_count = defaultdict(int)
    max_count = 0  # Máxima frecuencia de un carácter en la ventana
    max_len = 0
    left = 0

    for right, char in enumerate(s):
        char_count[char] += 1
        max_count = max(max_count, char_count[char])

        # Si necesitamos reemplazar más de k caracteres, contraer
        window_size = right - left + 1
        if window_size - max_count > k:
            char_count[s[left]] -= 1
            left += 1

        max_len = max(max_len, right - left + 1)

    return max_len


# Ejemplo de uso
if __name__ == "__main__":
    # Longest Substring Without Repeating Characters
    s = "abcabcbb"
    print(f"String: {s}")
    print(f"Longest substring without repeating: {length_of_longest_substring(s)}")

    # Longest Substring with K Distinct
    s2 = "eceba"
    k = 2
    print(f"\nString: {s2}, k={k}")
    print(f"Longest with at most {k} distinct: {longest_substring_k_distinct(s2, k)}")

    # Max Consecutive Ones
    nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
    k = 2
    print(f"\nArray: {nums}, k={k}")
    print(f"Max consecutive ones: {longest_ones(nums, k)}")
