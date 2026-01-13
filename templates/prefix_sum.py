"""
Prefix Sum Template
===================
Consultas de suma de rangos en O(1).
Time: O(n) para construir, O(1) por consulta
Space: O(n)

Cuándo usar:
- Múltiples consultas de suma en rangos
- Subarray Sum Equals K
- Product of Array Except Self
- Contiguous Array (con hash map)
"""

from typing import List
from collections import defaultdict


def build_prefix_sum(arr: List[int]) -> List[int]:
    """
    Construye array de prefix sum.
    prefix_sum[i] = suma de arr[0..i]
    """
    n = len(arr)
    if n == 0:
        return []

    prefix_sum = [0] * n
    prefix_sum[0] = arr[0]

    for i in range(1, n):
        prefix_sum[i] = prefix_sum[i - 1] + arr[i]

    return prefix_sum


def query_range(prefix_sum: List[int], left: int, right: int) -> int:
    """
    Consulta suma del rango [left, right] inclusive.
    Time: O(1)
    """
    if left == 0:
        return prefix_sum[right]
    return prefix_sum[right] - prefix_sum[left - 1]


# Variante: Prefix sum con índice 1-based (más fácil de usar)
def build_prefix_sum_1indexed(arr: List[int]) -> List[int]:
    """
    Construye prefix sum con índice 1-based.
    prefix_sum[0] = 0, prefix_sum[i] = suma de arr[0..i-1]
    """
    n = len(arr)
    prefix_sum = [0] * (n + 1)

    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + arr[i]

    return prefix_sum


def query_range_1indexed(prefix_sum: List[int], left: int, right: int) -> int:
    """Consulta suma del rango [left, right] inclusive (0-indexed en arr original)."""
    return prefix_sum[right + 1] - prefix_sum[left]


# Ejemplo: Subarray Sum Equals K
def subarray_sum(nums: List[int], k: int) -> int:
    """
    Cuenta subarrays que suman exactamente k.
    Usa prefix sum + hash map.
    """
    count = 0
    current_sum = 0
    prefix_counts = defaultdict(int)
    prefix_counts[0] = 1  # Suma 0 aparece una vez (vacío)

    for num in nums:
        current_sum += num

        # Si existe prefix_sum - k, hay un subarray que suma k
        if current_sum - k in prefix_counts:
            count += prefix_counts[current_sum - k]

        prefix_counts[current_sum] += 1

    return count


# Ejemplo: Contiguous Array (0s y 1s, encontrar subarray con igual cantidad)
def find_max_length(nums: List[int]) -> int:
    """
    Encuentra el subarray más largo con igual número de 0s y 1s.
    Truco: convertir 0s a -1s, buscar subarray que suma 0.
    """
    max_len = 0
    current_sum = 0
    sum_index = {0: -1}  # Primera vez que vimos esta suma

    for i, num in enumerate(nums):
        current_sum += 1 if num == 1 else -1

        if current_sum in sum_index:
            max_len = max(max_len, i - sum_index[current_sum])
        else:
            sum_index[current_sum] = i

    return max_len


# Ejemplo: Product of Array Except Self (sin división)
def product_except_self(nums: List[int]) -> List[int]:
    """
    Para cada posición, producto de todos los demás elementos.
    Usa prefix product y suffix product.
    """
    n = len(nums)
    result = [1] * n

    # Prefix products
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Suffix products
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


# Ejemplo: Range Sum Query 2D (matriz)
class NumMatrix:
    """
    Prefix sum 2D para consultas de suma en rectángulos.
    """

    def __init__(self, matrix: List[List[int]]):
        if not matrix or not matrix[0]:
            self.prefix = []
            return

        m, n = len(matrix), len(matrix[0])
        self.prefix = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m):
            for j in range(n):
                self.prefix[i + 1][j + 1] = (
                    self.prefix[i][j + 1] +
                    self.prefix[i + 1][j] -
                    self.prefix[i][j] +
                    matrix[i][j]
                )

    def sum_region(self, row1: int, col1: int, row2: int, col2: int) -> int:
        """Suma del rectángulo (row1,col1) a (row2,col2) inclusive."""
        return (
            self.prefix[row2 + 1][col2 + 1] -
            self.prefix[row1][col2 + 1] -
            self.prefix[row2 + 1][col1] +
            self.prefix[row1][col1]
        )


# Ejemplo de uso
if __name__ == "__main__":
    # Prefix Sum básico
    arr = [1, 2, 3, 4, 5]
    prefix = build_prefix_sum(arr)
    print(f"Array: {arr}")
    print(f"Prefix sum: {prefix}")
    print(f"Sum [1,3]: {query_range(prefix, 1, 3)}")  # 2+3+4 = 9

    # Subarray Sum Equals K
    nums = [1, 1, 1]
    k = 2
    print(f"\nArray: {nums}, k={k}")
    print(f"Count subarrays = {k}: {subarray_sum(nums, k)}")

    # Contiguous Array
    nums2 = [0, 1, 0, 1, 1, 0, 0]
    print(f"\nArray: {nums2}")
    print(f"Max length equal 0s and 1s: {find_max_length(nums2)}")

    # Product Except Self
    nums3 = [1, 2, 3, 4]
    print(f"\nArray: {nums3}")
    print(f"Product except self: {product_except_self(nums3)}")
