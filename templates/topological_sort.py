"""
Topological Sort Template
=========================
Ordenamiento topológico usando BFS (Kahn's algorithm) o DFS.
Time: O(V + E), Space: O(V)

Cuándo usar:
- Grafos dirigidos acíclicos (DAG)
- Ordenar tareas con dependencias
- Detectar ciclos en grafo dirigido
- Course Schedule problems
"""

from typing import List, Dict
from collections import deque, defaultdict


def find_indegree(graph: Dict[int, List[int]]) -> Dict[int, int]:
    """Calcula el indegree de cada nodo."""
    indegree = {node: 0 for node in graph}

    for node in graph:
        for neighbor in graph[node]:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1

    return indegree


def topo_sort_bfs(graph: Dict[int, List[int]]) -> List[int]:
    """
    Ordenamiento topológico usando BFS (Kahn's algorithm).
    Retorna lista ordenada o lista vacía si hay ciclo.
    """
    res = []
    q = deque()
    indegree = find_indegree(graph)

    # Agregar nodos con indegree 0
    for node in indegree:
        if indegree[node] == 0:
            q.append(node)

    while q:
        node = q.popleft()
        res.append(node)

        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                q.append(neighbor)

    # Si no procesamos todos los nodos, hay ciclo
    return res if len(res) == len(graph) else []


def topo_sort_dfs(graph: Dict[int, List[int]]) -> List[int]:
    """
    Ordenamiento topológico usando DFS.
    Retorna lista ordenada o lista vacía si hay ciclo.
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}
    result = []
    has_cycle = False

    def dfs(node):
        nonlocal has_cycle
        if has_cycle:
            return

        color[node] = GRAY

        for neighbor in graph.get(node, []):
            if neighbor not in color:
                color[neighbor] = WHITE
            if color[neighbor] == GRAY:
                has_cycle = True
                return
            if color[neighbor] == WHITE:
                dfs(neighbor)

        color[node] = BLACK
        result.append(node)

    for node in graph:
        if color[node] == WHITE:
            dfs(node)

    return [] if has_cycle else result[::-1]


# Ejemplo: Course Schedule (verificar si se pueden completar)
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """
    Verifica si es posible completar todos los cursos.
    prerequisites[i] = [a, b] significa que para tomar a, necesitas b.
    """
    graph = defaultdict(list)
    indegree = [0] * num_courses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1

    queue = deque([i for i in range(num_courses) if indegree[i] == 0])
    completed = 0

    while queue:
        course = queue.popleft()
        completed += 1

        for next_course in graph[course]:
            indegree[next_course] -= 1
            if indegree[next_course] == 0:
                queue.append(next_course)

    return completed == num_courses


# Ejemplo: Course Schedule II (encontrar un orden válido)
def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    """
    Encuentra un orden válido para tomar todos los cursos.
    Retorna lista vacía si no es posible.
    """
    graph = defaultdict(list)
    indegree = [0] * num_courses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1

    queue = deque([i for i in range(num_courses) if indegree[i] == 0])
    order = []

    while queue:
        course = queue.popleft()
        order.append(course)

        for next_course in graph[course]:
            indegree[next_course] -= 1
            if indegree[next_course] == 0:
                queue.append(next_course)

    return order if len(order) == num_courses else []


# Ejemplo: Alien Dictionary
def alien_order(words: List[str]) -> str:
    """
    Dado un diccionario de palabras en orden lexicográfico de un idioma alien,
    encuentra el orden de las letras.
    """
    # Construir grafo
    graph = {c: set() for word in words for c in word}

    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        min_len = min(len(w1), len(w2))

        # Caso inválido: prefijo más largo viene antes
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
            return ""

        for j in range(min_len):
            if w1[j] != w2[j]:
                graph[w1[j]].add(w2[j])
                break

    # Topological sort
    indegree = {c: 0 for c in graph}
    for node in graph:
        for neighbor in graph[node]:
            indegree[neighbor] += 1

    queue = deque([c for c in indegree if indegree[c] == 0])
    result = []

    while queue:
        c = queue.popleft()
        result.append(c)

        for neighbor in graph[c]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return ''.join(result) if len(result) == len(graph) else ""


# Ejemplo: Parallel Courses (mínimo de semestres)
def minimum_semesters(n: int, relations: List[List[int]]) -> int:
    """
    Encuentra el mínimo de semestres para completar todos los cursos.
    Retorna -1 si es imposible.
    """
    graph = defaultdict(list)
    indegree = [0] * (n + 1)

    for prev_course, next_course in relations:
        graph[prev_course].append(next_course)
        indegree[next_course] += 1

    queue = deque([i for i in range(1, n + 1) if indegree[i] == 0])
    semesters = 0
    completed = 0

    while queue:
        semesters += 1
        size = len(queue)

        for _ in range(size):
            course = queue.popleft()
            completed += 1

            for next_course in graph[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    queue.append(next_course)

    return semesters if completed == n else -1


# Ejemplo: All Topological Sorts
def all_topological_sorts(graph: Dict[int, List[int]]) -> List[List[int]]:
    """
    Genera todos los ordenamientos topológicos válidos.
    """
    indegree = find_indegree(graph)
    result = []
    path = []
    visited = set()

    def backtrack():
        if len(path) == len(graph):
            result.append(path[:])
            return

        for node in graph:
            if node not in visited and indegree[node] == 0:
                # Elegir
                visited.add(node)
                path.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                # Explorar
                backtrack()

                # Revertir
                visited.remove(node)
                path.pop()
                for neighbor in graph[node]:
                    indegree[neighbor] += 1

    backtrack()
    return result


# Ejemplo de uso
if __name__ == "__main__":
    # Course Schedule
    num_courses = 4
    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    print(f"Courses: {num_courses}, Prerequisites: {prerequisites}")
    print(f"Can finish: {can_finish(num_courses, prerequisites)}")
    print(f"Order: {find_order(num_courses, prerequisites)}")

    # Con ciclo
    prereqs_cycle = [[1, 0], [0, 1]]
    print(f"\nWith cycle: {prereqs_cycle}")
    print(f"Can finish: {can_finish(2, prereqs_cycle)}")

    # Minimum Semesters
    relations = [[1, 3], [2, 3]]
    print(f"\nRelations: {relations}")
    print(f"Min semesters: {minimum_semesters(3, relations)}")

    # Alien Dictionary
    words = ["wrt", "wrf", "er", "ett", "rftt"]
    print(f"\nAlien words: {words}")
    print(f"Alien order: {alien_order(words)}")
