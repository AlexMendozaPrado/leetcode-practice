"""
Sliding Window - Fixed Size Template
====================================
Ventana deslizante de tamaño fijo.
Time: O(n), Space: O(k) donde k = window_size

Cuándo usar:
- Subarray/Substring de tamaño fijo
- Promedio móvil
- Máximo/mínimo en ventana de tamaño k
"""

from typing import List
from collections import deque


def sliding_window_fixed(arr: List[int], k: int) -> any:
    """
    Ventana deslizante de tamaño fijo k.
    Personalizar la lógica según el problema.
    """
    if len(arr) < k:
        return None

    # Inicializar ventana con los primeros k elementos
    window_sum = sum(arr[:k])  # O el estado que necesites
    ans = window_sum

    for right in range(k, len(arr)):
        left = right - k

        # Remover elemento izquierdo de la ventana
        window_sum -= arr[left]

        # Agregar elemento derecho a la ventana
        window_sum += arr[right]

        # Actualizar respuesta
        ans = optimal(ans, window_sum)

    return ans


def optimal(ans, window):
    """Función para determinar el óptimo - personalizar."""
    return max(ans, window)


# Ejemplo: Maximum Sum Subarray of Size K
def max_sum_subarray(arr: List[int], k: int) -> int:
    """Encuentra la suma máxima de un subarray de tamaño k."""
    if len(arr) < k:
        return 0

    window_sum = sum(arr[:k])
    max_sum = window_sum

    for right in range(k, len(arr)):
        window_sum = window_sum - arr[right - k] + arr[right]
        max_sum = max(max_sum, window_sum)

    return max_sum


# Ejemplo: Find All Averages of Subarrays of Size K
def find_averages(arr: List[int], k: int) -> List[float]:
    """Encuentra el promedio de cada subarray de tamaño k."""
    result = []
    window_sum = sum(arr[:k])
    result.append(window_sum / k)

    for right in range(k, len(arr)):
        window_sum = window_sum - arr[right - k] + arr[right]
        result.append(window_sum / k)

    return result


# Ejemplo: Maximum of All Subarrays of Size K (usando deque)
def max_of_subarrays(arr: List[int], k: int) -> List[int]:
    """
    Encuentra el máximo de cada subarray de tamaño k.
    Usa monotonic deque para O(n).
    """
    result = []
    dq = deque()  # Almacena índices

    for i in range(len(arr)):
        # Remover elementos fuera de la ventana
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Remover elementos menores que el actual
        while dq and arr[dq[-1]] < arr[i]:
            dq.pop()

        dq.append(i)

        # Agregar máximo al resultado (cuando la ventana está completa)
        if i >= k - 1:
            result.append(arr[dq[0]])

    return result


# Ejemplo: Contains Duplicate II
def contains_nearby_duplicate(nums: List[int], k: int) -> bool:
    """
    Verifica si hay duplicados dentro de una ventana de tamaño k.
    """
    window = set()

    for i, num in enumerate(nums):
        if num in window:
            return True

        window.add(num)

        # Mantener ventana de tamaño k
        if len(window) > k:
            window.remove(nums[i - k])

    return False


# Ejemplo de uso
if __name__ == "__main__":
    arr = [1, 3, 2, 6, -1, 4, 1, 8, 2]
    k = 5

    print(f"Array: {arr}, k={k}")
    print(f"Max sum subarray: {max_sum_subarray(arr, k)}")
    print(f"Averages: {find_averages(arr, k)}")

    arr2 = [1, 3, -1, -3, 5, 3, 6, 7]
    k2 = 3
    print(f"\nArray: {arr2}, k={k2}")
    print(f"Max of each subarray: {max_of_subarrays(arr2, k2)}")
