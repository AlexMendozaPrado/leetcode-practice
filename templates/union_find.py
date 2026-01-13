"""
Union Find (Disjoint Set Union) Template
========================================
Estructura para manejar conjuntos disjuntos con operaciones eficientes.
Time: O(α(n)) amortizado por operación (prácticamente O(1))
Space: O(n)

Cuándo usar:
- Conectar componentes
- Verificar si dos elementos están conectados
- Contar componentes conectados
- Detectar ciclos en grafo no dirigido
- Problemas de "agrupar" elementos
"""

from typing import List


class UnionFind:
    """
    Union-Find con path compression y union by rank.
    """

    def __init__(self, n: int = 0):
        self.parent = list(range(n))  # Cada nodo es su propio padre
        self.rank = [0] * n           # Rank para union by rank
        self.count = n                # Número de componentes

    def find(self, x: int) -> int:
        """
        Encuentra el representante del conjunto con path compression.
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Une dos conjuntos. Retorna True si se unieron, False si ya estaban unidos.
        """
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        # Union by rank
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        self.parent[root_y] = root_x

        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        """Verifica si dos elementos están en el mismo conjunto."""
        return self.find(x) == self.find(y)

    def get_count(self) -> int:
        """Retorna el número de componentes."""
        return self.count


class UnionFindDict:
    """
    Union-Find usando diccionario (para elementos no numéricos).
    """

    def __init__(self):
        self.parent = {}

    def find(self, x):
        """Encuentra el representante con path compression."""
        if x not in self.parent:
            self.parent[x] = x

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    def union(self, x, y):
        """Une dos conjuntos."""
        self.parent[self.find(x)] = self.find(y)

    def connected(self, x, y) -> bool:
        """Verifica si están conectados."""
        return self.find(x) == self.find(y)


# Ejemplo: Number of Connected Components
def count_components(n: int, edges: List[List[int]]) -> int:
    """
    Cuenta el número de componentes conectados.
    """
    uf = UnionFind(n)

    for u, v in edges:
        uf.union(u, v)

    return uf.get_count()


# Ejemplo: Number of Islands II (con adiciones dinámicas)
def num_islands2(m: int, n: int, positions: List[List[int]]) -> List[int]:
    """
    Cuenta islas después de cada adición de tierra.
    """
    parent = {}
    count = 0
    result = []
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    def find(x):
        if x not in parent:
            return None
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        nonlocal count
        root_x, root_y = find(x), find(y)
        if root_x != root_y:
            parent[root_x] = root_y
            count -= 1

    for r, c in positions:
        if (r, c) in parent:
            result.append(count)
            continue

        parent[(r, c)] = (r, c)
        count += 1

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and (nr, nc) in parent:
                union((r, c), (nr, nc))

        result.append(count)

    return result


# Ejemplo: Redundant Connection (detectar ciclo)
def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    """
    Encuentra la arista que crea un ciclo.
    """
    n = len(edges)
    uf = UnionFind(n + 1)

    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]  # Ya estaban conectados

    return []


# Ejemplo: Accounts Merge
def accounts_merge(accounts: List[List[str]]) -> List[List[str]]:
    """
    Fusiona cuentas que comparten al menos un email.
    accounts[i] = [name, email1, email2, ...]
    """
    from collections import defaultdict

    uf = UnionFindDict()
    email_to_name = {}

    # Unir emails de la misma cuenta
    for account in accounts:
        name = account[0]
        first_email = account[1]

        for email in account[1:]:
            email_to_name[email] = name
            uf.union(email, first_email)

    # Agrupar emails por su representante
    groups = defaultdict(list)
    for email in email_to_name:
        root = uf.find(email)
        groups[root].append(email)

    # Formatear resultado
    result = []
    for root, emails in groups.items():
        name = email_to_name[root]
        result.append([name] + sorted(emails))

    return result


# Ejemplo: Longest Consecutive Sequence
def longest_consecutive(nums: List[int]) -> int:
    """
    Encuentra la longitud de la secuencia consecutiva más larga.
    """
    if not nums:
        return 0

    uf = UnionFindDict()
    num_set = set(nums)

    for num in nums:
        uf.find(num)  # Inicializar

        if num + 1 in num_set:
            uf.union(num, num + 1)
        if num - 1 in num_set:
            uf.union(num, num - 1)

    # Contar elementos por grupo
    from collections import Counter
    groups = Counter(uf.find(num) for num in nums)

    return max(groups.values())


# Ejemplo: Graph Valid Tree
def valid_tree(n: int, edges: List[List[int]]) -> bool:
    """
    Verifica si el grafo es un árbol válido.
    Un árbol tiene n-1 aristas y es conexo.
    """
    if len(edges) != n - 1:
        return False

    uf = UnionFind(n)

    for u, v in edges:
        if not uf.union(u, v):
            return False  # Ciclo detectado

    return uf.get_count() == 1


# Ejemplo: Earliest Moment When Everyone Becomes Friends
def earliest_acq(logs: List[List[int]], n: int) -> int:
    """
    Encuentra el momento más temprano cuando todos están conectados.
    logs[i] = [timestamp, person_a, person_b]
    """
    logs.sort()
    uf = UnionFind(n)

    for timestamp, a, b in logs:
        uf.union(a, b)
        if uf.get_count() == 1:
            return timestamp

    return -1


# Ejemplo de uso
if __name__ == "__main__":
    # Connected Components
    n = 5
    edges = [[0, 1], [1, 2], [3, 4]]
    print(f"Nodes: {n}, Edges: {edges}")
    print(f"Components: {count_components(n, edges)}")

    # Redundant Connection
    edges2 = [[1, 2], [1, 3], [2, 3]]
    print(f"\nEdges: {edges2}")
    print(f"Redundant: {find_redundant_connection(edges2)}")

    # Valid Tree
    n = 5
    edges3 = [[0, 1], [0, 2], [0, 3], [1, 4]]
    print(f"\nNodes: {n}, Edges: {edges3}")
    print(f"Is valid tree: {valid_tree(n, edges3)}")

    # Accounts Merge
    accounts = [
        ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
        ["John", "johnsmith@mail.com", "john00@mail.com"],
        ["Mary", "mary@mail.com"],
        ["John", "johnnybravo@mail.com"]
    ]
    print(f"\nAccounts merge:")
    for acc in accounts_merge(accounts):
        print(f"  {acc}")
