"""
DFS on Graph Template
=====================
Búsqueda en profundidad en grafo con tracking de visitados.
Time: O(V + E), Space: O(V)

Cuándo usar:
- Detectar ciclos
- Encontrar componentes conectados
- Verificar si existe camino
- Recorrer todas las posibilidades
"""

from typing import List, Dict, Set
from collections import defaultdict


def dfs(node, visited: Set, graph: Dict):
    """
    DFS básico en grafo.
    Modifica visited in-place.
    """
    for neighbor in graph.get(node, []):
        if neighbor in visited:
            continue
        visited.add(neighbor)
        dfs(neighbor, visited, graph)


def dfs_iterative(start, graph: Dict) -> Set:
    """
    DFS iterativo usando stack.
    Retorna conjunto de nodos visitados.
    """
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue

        visited.add(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                stack.append(neighbor)

    return visited


# Ejemplo: Number of Connected Components
def count_components(n: int, edges: List[List[int]]) -> int:
    """
    Cuenta el número de componentes conectados en grafo no dirigido.
    """
    # Construir grafo
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()
    components = 0

    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    for node in range(n):
        if node not in visited:
            dfs(node)
            components += 1

    return components


# Ejemplo: Detect Cycle in Directed Graph
def has_cycle_directed(n: int, edges: List[List[int]]) -> bool:
    """
    Detecta si hay ciclo en grafo dirigido.
    Usa tres estados: WHITE (no visitado), GRAY (en proceso), BLACK (terminado).
    """
    WHITE, GRAY, BLACK = 0, 1, 2

    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    color = [WHITE] * n

    def dfs(node) -> bool:
        color[node] = GRAY

        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                return True  # Ciclo encontrado
            if color[neighbor] == WHITE and dfs(neighbor):
                return True

        color[node] = BLACK
        return False

    for node in range(n):
        if color[node] == WHITE:
            if dfs(node):
                return True

    return False


# Ejemplo: Detect Cycle in Undirected Graph
def has_cycle_undirected(n: int, edges: List[List[int]]) -> bool:
    """
    Detecta si hay ciclo en grafo no dirigido.
    """
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()

    def dfs(node, parent) -> bool:
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True  # Encontramos un nodo visitado que no es el padre

        return False

    for node in range(n):
        if node not in visited:
            if dfs(node, -1):
                return True

    return False


# Ejemplo: Clone Graph
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node: Node) -> Node:
    """Clona un grafo."""
    if not node:
        return None

    cloned = {}

    def dfs(original):
        if original in cloned:
            return cloned[original]

        copy = Node(original.val)
        cloned[original] = copy

        for neighbor in original.neighbors:
            copy.neighbors.append(dfs(neighbor))

        return copy

    return dfs(node)


# Ejemplo: All Paths From Source to Target (DAG)
def all_paths_source_target(graph: List[List[int]]) -> List[List[int]]:
    """
    Encuentra todos los caminos de 0 a n-1 en un DAG.
    graph[i] = lista de nodos alcanzables desde i.
    """
    n = len(graph)
    target = n - 1
    result = []

    def dfs(node, path):
        if node == target:
            result.append(path[:])
            return

        for neighbor in graph[node]:
            path.append(neighbor)
            dfs(neighbor, path)
            path.pop()

    dfs(0, [0])
    return result


# Ejemplo: Course Schedule (puede completar todos los cursos)
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """
    Verifica si es posible completar todos los cursos (no hay ciclo).
    prerequisites[i] = [a, b] significa que para tomar a, necesitas b.
    """
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # 0 = no visitado, 1 = visitando, 2 = visitado
    state = [0] * num_courses

    def has_cycle(course):
        if state[course] == 1:
            return True  # Ciclo
        if state[course] == 2:
            return False  # Ya procesado

        state[course] = 1  # Visitando

        for next_course in graph[course]:
            if has_cycle(next_course):
                return True

        state[course] = 2  # Visitado
        return False

    for course in range(num_courses):
        if has_cycle(course):
            return False

    return True


# Ejemplo de uso
if __name__ == "__main__":
    # Connected Components
    n = 5
    edges = [[0, 1], [1, 2], [3, 4]]
    print(f"Nodes: {n}, Edges: {edges}")
    print(f"Connected components: {count_components(n, edges)}")

    # Cycle Detection (Directed)
    edges_directed = [[0, 1], [1, 2], [2, 0]]
    print(f"\nDirected edges: {edges_directed}")
    print(f"Has cycle (directed): {has_cycle_directed(3, edges_directed)}")

    # Course Schedule
    prereqs = [[1, 0], [0, 1]]
    print(f"\nPrerequisites: {prereqs}")
    print(f"Can finish courses: {can_finish(2, prereqs)}")

    # All Paths
    graph = [[1, 2], [3], [3], []]
    print(f"\nGraph: {graph}")
    print(f"All paths 0 to {len(graph)-1}: {all_paths_source_target(graph)}")
