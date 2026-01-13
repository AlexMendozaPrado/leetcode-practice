"""
Two Pointers - Same Direction Template
======================================
Dos punteros moviéndose en la misma dirección (slow/fast).
Time: O(n), Space: O(1)

Cuándo usar:
- Remover duplicados in-place
- Detectar ciclos (Floyd's algorithm)
- Particionar arrays
- Merge de arrays ordenados
"""

from typing import List, Optional


def two_pointers_same(arr: List[int]) -> any:
    """
    Dos punteros moviéndose en la misma dirección.
    Slow pointer marca la posición de escritura.
    Fast pointer explora el array.
    """
    slow, fast = 0, 0

    while fast < len(arr):
        # Procesar elemento actual
        if condition(arr[slow], arr[fast]):
            # Mover slow solo cuando se cumple la condición
            arr[slow] = arr[fast]  # O alguna otra operación
            slow += 1

        # Fast pointer siempre avanza
        fast += 1

    return slow  # Retorna nueva longitud o lo que necesites


def condition(slow_val, fast_val) -> bool:
    """Condición para mover el puntero lento."""
    pass


# Ejemplo: Remove Duplicates from Sorted Array
def remove_duplicates(nums: List[int]) -> int:
    """
    Remueve duplicados in-place de array ordenado.
    Retorna la nueva longitud.
    """
    if not nums:
        return 0

    slow = 0

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]

    return slow + 1


# Ejemplo: Move Zeroes
def move_zeroes(nums: List[int]) -> None:
    """Mueve todos los ceros al final manteniendo orden relativo."""
    slow = 0

    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


# Ejemplo: Remove Element
def remove_element(nums: List[int], val: int) -> int:
    """Remueve todas las ocurrencias de val in-place."""
    slow = 0

    for fast in range(len(nums)):
        if nums[fast] != val:
            nums[slow] = nums[fast]
            slow += 1

    return slow


# Ejemplo: Cycle Detection (Floyd's Algorithm)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head: Optional[ListNode]) -> bool:
    """Detecta si una linked list tiene ciclo."""
    if not head or not head.next:
        return False

    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


def find_cycle_start(head: Optional[ListNode]) -> Optional[ListNode]:
    """Encuentra el inicio del ciclo en una linked list."""
    if not head or not head.next:
        return None

    slow = fast = head

    # Detectar si hay ciclo
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None  # No hay ciclo

    # Encontrar inicio del ciclo
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow


# Ejemplo de uso
if __name__ == "__main__":
    # Remove Duplicates
    nums = [1, 1, 2, 2, 3, 4, 4, 5]
    new_len = remove_duplicates(nums)
    print(f"After removing duplicates: {nums[:new_len]}")

    # Move Zeroes
    nums = [0, 1, 0, 3, 12]
    move_zeroes(nums)
    print(f"After moving zeroes: {nums}")

    # Remove Element
    nums = [3, 2, 2, 3]
    new_len = remove_element(nums, 3)
    print(f"After removing 3: {nums[:new_len]}")
