"""
Monotonic Stack Template
========================
Stack que mantiene elementos en orden monótono.
Time: O(n), Space: O(n)

Cuándo usar:
- Next Greater Element
- Next Smaller Element
- Daily Temperatures
- Largest Rectangle in Histogram
- Problemas de "encontrar el siguiente mayor/menor"
"""

from typing import List


def mono_stack_next_greater(nums: List[int]) -> List[int]:
    """
    Encuentra el siguiente elemento mayor para cada elemento.
    Retorna -1 si no existe.
    Usa stack decreciente.
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # Stack de índices

    for i in range(n):
        # Mientras el tope sea menor que el actual
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)

    return result


def mono_stack_next_smaller(nums: List[int]) -> List[int]:
    """
    Encuentra el siguiente elemento menor para cada elemento.
    Retorna -1 si no existe.
    Usa stack creciente.
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # Stack de índices

    for i in range(n):
        # Mientras el tope sea mayor que el actual
        while stack and nums[stack[-1]] > nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)

    return result


def mono_stack_prev_greater(nums: List[int]) -> List[int]:
    """
    Encuentra el elemento mayor anterior para cada elemento.
    Retorna -1 si no existe.
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # Stack de índices

    for i in range(n):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()

        if stack:
            result[i] = nums[stack[-1]]

        stack.append(i)

    return result


def mono_stack_prev_smaller(nums: List[int]) -> List[int]:
    """
    Encuentra el elemento menor anterior para cada elemento.
    Retorna -1 si no existe.
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # Stack de índices

    for i in range(n):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()

        if stack:
            result[i] = nums[stack[-1]]

        stack.append(i)

    return result


# Ejemplo: Daily Temperatures (días hasta temperatura más cálida)
def daily_temperatures(temperatures: List[int]) -> List[int]:
    """
    Para cada día, encuentra cuántos días hasta una temperatura más cálida.
    """
    n = len(temperatures)
    result = [0] * n
    stack = []  # Stack de índices

    for i in range(n):
        while stack and temperatures[stack[-1]] < temperatures[i]:
            prev_idx = stack.pop()
            result[prev_idx] = i - prev_idx
        stack.append(i)

    return result


# Ejemplo: Next Greater Element I
def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    """
    Para cada elemento de nums1, encuentra el siguiente mayor en nums2.
    nums1 es subconjunto de nums2.
    """
    # Construir mapa de siguiente mayor para nums2
    next_greater = {}
    stack = []

    for num in nums2:
        while stack and stack[-1] < num:
            next_greater[stack.pop()] = num
        stack.append(num)

    return [next_greater.get(num, -1) for num in nums1]


# Ejemplo: Next Greater Element II (array circular)
def next_greater_elements_circular(nums: List[int]) -> List[int]:
    """
    Next greater element pero el array es circular.
    """
    n = len(nums)
    result = [-1] * n
    stack = []

    # Recorrer el array dos veces para simular circularidad
    for i in range(2 * n):
        while stack and nums[stack[-1]] < nums[i % n]:
            result[stack.pop()] = nums[i % n]

        if i < n:
            stack.append(i)

    return result


# Ejemplo: Largest Rectangle in Histogram
def largest_rectangle_area(heights: List[int]) -> int:
    """
    Encuentra el rectángulo más grande en el histograma.
    """
    stack = []  # Stack de índices
    max_area = 0
    heights = heights + [0]  # Agregar 0 para forzar vaciado del stack

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area


# Ejemplo: Maximal Rectangle (en matriz binaria)
def maximal_rectangle(matrix: List[List[str]]) -> int:
    """
    Encuentra el rectángulo más grande de 1s en matriz binaria.
    Usa Largest Rectangle in Histogram para cada fila.
    """
    if not matrix:
        return 0

    rows, cols = len(matrix), len(matrix[0])
    heights = [0] * cols
    max_area = 0

    for row in matrix:
        # Actualizar histograma
        for i in range(cols):
            heights[i] = heights[i] + 1 if row[i] == '1' else 0

        # Calcular área máxima para esta fila
        max_area = max(max_area, largest_rectangle_area(heights[:]))

    return max_area


# Ejemplo: Trapping Rain Water
def trap(height: List[int]) -> int:
    """
    Calcula el agua atrapada entre barras.
    """
    stack = []
    water = 0

    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()
            if not stack:
                break
            left = stack[-1]
            width = i - left - 1
            bounded_height = min(height[left], h) - height[bottom]
            water += width * bounded_height

        stack.append(i)

    return water


# Ejemplo: Remove K Digits (para obtener el número más pequeño)
def remove_k_digits(num: str, k: int) -> str:
    """
    Remueve k dígitos para obtener el número más pequeño.
    """
    stack = []

    for digit in num:
        while k > 0 and stack and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)

    # Remover dígitos restantes del final
    stack = stack[:-k] if k else stack

    # Remover ceros iniciales y manejar string vacío
    return ''.join(stack).lstrip('0') or '0'


# Ejemplo: 132 Pattern
def find132pattern(nums: List[int]) -> bool:
    """
    Verifica si existe patrón i < j < k con nums[i] < nums[k] < nums[j].
    """
    stack = []
    third = float('-inf')  # nums[k] - el segundo más grande

    # Recorrer de derecha a izquierda
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] < third:
            return True

        while stack and stack[-1] < nums[i]:
            third = stack.pop()

        stack.append(nums[i])

    return False


# Ejemplo de uso
if __name__ == "__main__":
    # Next Greater Element
    nums = [2, 1, 2, 4, 3]
    print(f"Array: {nums}")
    print(f"Next greater: {mono_stack_next_greater(nums)}")
    print(f"Next smaller: {mono_stack_next_smaller(nums)}")

    # Daily Temperatures
    temps = [73, 74, 75, 71, 69, 72, 76, 73]
    print(f"\nTemperatures: {temps}")
    print(f"Days until warmer: {daily_temperatures(temps)}")

    # Largest Rectangle
    heights = [2, 1, 5, 6, 2, 3]
    print(f"\nHistogram: {heights}")
    print(f"Largest rectangle: {largest_rectangle_area(heights)}")

    # Trapping Rain Water
    height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    print(f"\nHeight: {height}")
    print(f"Trapped water: {trap(height)}")

    # Remove K Digits
    num = "1432219"
    k = 3
    print(f"\nNumber: {num}, k={k}")
    print(f"Smallest after removing {k}: {remove_k_digits(num, k)}")
