"""
Sliding Window - Flexible Shortest Template
===========================================
Ventana deslizante flexible - encontrar la más corta válida.
Time: O(n), Space: O(k)

Cuándo usar:
- Encontrar el subarray/substring más corto que cumple una condición
- Minimum Size Subarray Sum
- Minimum Window Substring
"""

from typing import List
from collections import defaultdict
import math


def sliding_window_flexible_shortest(arr: List[int]) -> int:
    """
    Ventana deslizante flexible - encontrar la más corta válida.
    Patrón: expandir hasta válida, contraer mientras sea válida.
    """
    # Inicializar estado de ventana
    window = defaultdict(int)  # O la estructura que necesites
    ans = float('inf')
    left = 0

    for right in range(len(arr)):
        # Agregar elemento derecho a la ventana
        window[arr[right]] += 1

        # Contraer mientras la ventana sea válida (y actualizar respuesta)
        while valid(window):
            # La ventana es válida aquí - actualizar respuesta
            ans = min(ans, right - left + 1)

            # Remover elemento izquierdo de la ventana
            window[arr[left]] -= 1
            if window[arr[left]] == 0:
                del window[arr[left]]
            left += 1

    return ans if ans != float('inf') else 0


def valid(window) -> bool:
    """Condición de validez - personalizar según problema."""
    pass


# Ejemplo: Minimum Size Subarray Sum
def min_subarray_len(target: int, nums: List[int]) -> int:
    """
    Encuentra el subarray más corto cuya suma >= target.
    """
    min_len = float('inf')
    window_sum = 0
    left = 0

    for right in range(len(nums)):
        window_sum += nums[right]

        # Contraer mientras la suma sea suficiente
        while window_sum >= target:
            min_len = min(min_len, right - left + 1)
            window_sum -= nums[left]
            left += 1

    return min_len if min_len != float('inf') else 0


# Ejemplo: Minimum Window Substring
def min_window(s: str, t: str) -> str:
    """
    Encuentra el substring más corto de s que contiene todos los caracteres de t.
    """
    if not s or not t:
        return ""

    # Contador de caracteres necesarios
    need = defaultdict(int)
    for char in t:
        need[char] += 1

    # Estado de la ventana
    have = defaultdict(int)
    required = len(need)  # Caracteres únicos que necesitamos
    formed = 0  # Cuántos caracteres únicos tenemos en cantidad suficiente

    min_len = float('inf')
    min_left = 0
    left = 0

    for right, char in enumerate(s):
        # Agregar carácter a la ventana
        have[char] += 1

        # Verificar si este carácter satisface el requisito
        if char in need and have[char] == need[char]:
            formed += 1

        # Contraer mientras tengamos todos los caracteres
        while formed == required:
            # Actualizar respuesta
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_left = left

            # Remover carácter izquierdo
            left_char = s[left]
            have[left_char] -= 1
            if left_char in need and have[left_char] < need[left_char]:
                formed -= 1
            left += 1

    return "" if min_len == float('inf') else s[min_left:min_left + min_len]


# Ejemplo: Shortest Subarray with Sum at Least K (puede tener negativos)
def shortest_subarray(nums: List[int], k: int) -> int:
    """
    Encuentra el subarray más corto con suma >= k.
    Usa prefix sum + monotonic deque para manejar negativos.
    """
    from collections import deque

    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]

    min_len = float('inf')
    dq = deque()  # Almacena índices con prefix sum creciente

    for i in range(n + 1):
        # Encontrar subarrays válidos
        while dq and prefix[i] - prefix[dq[0]] >= k:
            min_len = min(min_len, i - dq.popleft())

        # Mantener deque monótona creciente
        while dq and prefix[i] <= prefix[dq[-1]]:
            dq.pop()

        dq.append(i)

    return min_len if min_len != float('inf') else -1


# Ejemplo de uso
if __name__ == "__main__":
    # Minimum Size Subarray Sum
    nums = [2, 3, 1, 2, 4, 3]
    target = 7
    print(f"Array: {nums}, target={target}")
    print(f"Min subarray length: {min_subarray_len(target, nums)}")

    # Minimum Window Substring
    s = "ADOBECODEBANC"
    t = "ABC"
    print(f"\nString: {s}, pattern: {t}")
    print(f"Min window: {min_window(s, t)}")

    # Shortest Subarray with Sum at Least K
    nums2 = [2, -1, 2]
    k = 3
    print(f"\nArray: {nums2}, k={k}")
    print(f"Shortest subarray: {shortest_subarray(nums2, k)}")
