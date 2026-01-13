"""
DFS on Tree Template
====================
Búsqueda en profundidad en árbol binario.
Time: O(n), Space: O(h) donde h = altura del árbol

Cuándo usar:
- Recorrer todo el árbol
- Buscar un valor específico
- Calcular propiedades del árbol (altura, suma, etc.)
- Problemas de ancestros/descendientes
"""

from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def dfs(root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
    """
    DFS básico para buscar un valor en árbol binario.
    """
    if root is None:
        return None

    if root.val == target:
        return root

    # Buscar en subárbol izquierdo
    left = dfs(root.left, target)
    if left is not None:
        return left

    # Buscar en subárbol derecho
    return dfs(root.right, target)


# Variante: Preorder Traversal (Root -> Left -> Right)
def preorder(root: Optional[TreeNode]) -> List[int]:
    """Recorrido preorder."""
    result = []

    def traverse(node):
        if node is None:
            return
        result.append(node.val)  # Visitar raíz
        traverse(node.left)       # Izquierda
        traverse(node.right)      # Derecha

    traverse(root)
    return result


# Variante: Inorder Traversal (Left -> Root -> Right)
def inorder(root: Optional[TreeNode]) -> List[int]:
    """Recorrido inorder (ordenado para BST)."""
    result = []

    def traverse(node):
        if node is None:
            return
        traverse(node.left)       # Izquierda
        result.append(node.val)   # Visitar raíz
        traverse(node.right)      # Derecha

    traverse(root)
    return result


# Variante: Postorder Traversal (Left -> Right -> Root)
def postorder(root: Optional[TreeNode]) -> List[int]:
    """Recorrido postorder."""
    result = []

    def traverse(node):
        if node is None:
            return
        traverse(node.left)       # Izquierda
        traverse(node.right)      # Derecha
        result.append(node.val)   # Visitar raíz

    traverse(root)
    return result


# Ejemplo: Maximum Depth of Binary Tree
def max_depth(root: Optional[TreeNode]) -> int:
    """Calcula la profundidad máxima del árbol."""
    if root is None:
        return 0

    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)

    return max(left_depth, right_depth) + 1


# Ejemplo: Path Sum (existe camino con suma target)
def has_path_sum(root: Optional[TreeNode], target_sum: int) -> bool:
    """Verifica si existe camino raíz-hoja con suma target."""
    if root is None:
        return False

    # Si es hoja, verificar suma
    if root.left is None and root.right is None:
        return root.val == target_sum

    # Buscar en subárboles con suma restante
    remaining = target_sum - root.val
    return (has_path_sum(root.left, remaining) or
            has_path_sum(root.right, remaining))


# Ejemplo: Lowest Common Ancestor
def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """Encuentra el ancestro común más bajo de p y q."""
    if root is None or root == p or root == q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root  # p y q están en diferentes subárboles

    return left if left else right


# Ejemplo: Validate BST
def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """Verifica si el árbol es un BST válido."""

    def validate(node, min_val, max_val):
        if node is None:
            return True

        if node.val <= min_val or node.val >= max_val:
            return False

        return (validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val))

    return validate(root, float('-inf'), float('inf'))


# Ejemplo: Diameter of Binary Tree
def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    """Calcula el diámetro (camino más largo entre dos nodos)."""
    diameter = 0

    def depth(node):
        nonlocal diameter
        if node is None:
            return 0

        left_depth = depth(node.left)
        right_depth = depth(node.right)

        # Actualizar diámetro si el camino por este nodo es más largo
        diameter = max(diameter, left_depth + right_depth)

        return max(left_depth, right_depth) + 1

    depth(root)
    return diameter


# Ejemplo: Serialize and Deserialize (Preorder)
def serialize(root: Optional[TreeNode]) -> str:
    """Serializa árbol a string."""
    def helper(node):
        if node is None:
            return "null"
        return f"{node.val},{helper(node.left)},{helper(node.right)}"

    return helper(root)


def deserialize(data: str) -> Optional[TreeNode]:
    """Deserializa string a árbol."""
    values = iter(data.split(','))

    def helper():
        val = next(values)
        if val == "null":
            return None
        node = TreeNode(int(val))
        node.left = helper()
        node.right = helper()
        return node

    return helper()


# Ejemplo de uso
if __name__ == "__main__":
    # Crear árbol de ejemplo
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    print("Traversals:")
    print(f"Preorder: {preorder(root)}")
    print(f"Inorder: {inorder(root)}")
    print(f"Postorder: {postorder(root)}")

    print(f"\nMax depth: {max_depth(root)}")
    print(f"Has path sum 7: {has_path_sum(root, 7)}")  # 1->2->4 = 7
    print(f"Diameter: {diameter_of_binary_tree(root)}")
