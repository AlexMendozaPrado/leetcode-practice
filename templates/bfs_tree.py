"""
BFS on Tree Template
====================
Búsqueda en anchura en árbol (level order traversal).
Time: O(n), Space: O(w) donde w = ancho máximo del árbol

Cuándo usar:
- Level order traversal
- Encontrar nodos a cierta profundidad
- Encontrar el camino más corto en árbol
- Problemas nivel por nivel
"""

from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def bfs(root: Optional[TreeNode]) -> List[int]:
    """
    BFS básico en árbol binario.
    Retorna lista de valores en orden de nivel.
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        result.append(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result


# Ejemplo: Level Order Traversal (separado por niveles)
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """
    Retorna valores agrupados por nivel.
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(current_level)

    return result


# Ejemplo: Level Order Traversal Bottom Up
def level_order_bottom(root: Optional[TreeNode]) -> List[List[int]]:
    """
    Retorna valores por nivel, de abajo hacia arriba.
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(current_level)

    return result[::-1]  # Revertir al final


# Ejemplo: Zigzag Level Order
def zigzag_level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """
    Level order pero alternando dirección en cada nivel.
    """
    if not root:
        return []

    result = []
    queue = deque([root])
    left_to_right = True

    while queue:
        level_size = len(queue)
        current_level = deque()

        for _ in range(level_size):
            node = queue.popleft()

            if left_to_right:
                current_level.append(node.val)
            else:
                current_level.appendleft(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(list(current_level))
        left_to_right = not left_to_right

    return result


# Ejemplo: Right Side View
def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """
    Retorna los nodos visibles desde el lado derecho.
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)

        for i in range(level_size):
            node = queue.popleft()

            # Último nodo del nivel es visible desde la derecha
            if i == level_size - 1:
                result.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return result


# Ejemplo: Minimum Depth of Binary Tree
def min_depth(root: Optional[TreeNode]) -> int:
    """
    Encuentra la profundidad mínima (camino más corto a una hoja).
    BFS es mejor que DFS porque para en la primera hoja encontrada.
    """
    if not root:
        return 0

    queue = deque([(root, 1)])  # (nodo, profundidad)

    while queue:
        node, depth = queue.popleft()

        # Si es hoja, retornamos (primer hoja encontrada en BFS)
        if not node.left and not node.right:
            return depth

        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))

    return 0


# Ejemplo: Average of Levels
def average_of_levels(root: Optional[TreeNode]) -> List[float]:
    """
    Calcula el promedio de cada nivel.
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        level_sum = 0

        for _ in range(level_size):
            node = queue.popleft()
            level_sum += node.val

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level_sum / level_size)

    return result


# Ejemplo: Cousins in Binary Tree
def is_cousins(root: Optional[TreeNode], x: int, y: int) -> bool:
    """
    Verifica si x e y son primos (mismo nivel, diferentes padres).
    """
    if not root:
        return False

    queue = deque([(root, None)])  # (nodo, padre)
    x_info = y_info = None

    while queue:
        level_size = len(queue)

        for _ in range(level_size):
            node, parent = queue.popleft()

            if node.val == x:
                x_info = parent
            if node.val == y:
                y_info = parent

            if node.left:
                queue.append((node.left, node))
            if node.right:
                queue.append((node.right, node))

        # Verificar si encontramos ambos en este nivel
        if x_info and y_info:
            return x_info != y_info  # Mismo nivel, diferentes padres
        if x_info or y_info:
            return False  # Solo uno encontrado en este nivel

    return False


# Ejemplo de uso
if __name__ == "__main__":
    # Crear árbol de ejemplo
    #       3
    #      / \
    #     9  20
    #       /  \
    #      15   7
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    print("Tree traversals:")
    print(f"BFS: {bfs(root)}")
    print(f"Level order: {level_order(root)}")
    print(f"Level order bottom: {level_order_bottom(root)}")
    print(f"Zigzag: {zigzag_level_order(root)}")
    print(f"Right side view: {right_side_view(root)}")
    print(f"Min depth: {min_depth(root)}")
    print(f"Average of levels: {average_of_levels(root)}")
