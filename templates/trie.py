"""
Trie (Prefix Tree) Template
===========================
Estructura para almacenar y buscar strings eficientemente.
Time: O(m) por operación donde m = longitud de la palabra
Space: O(n * m) donde n = número de palabras

Cuándo usar:
- Autocompletado
- Búsqueda de prefijos
- Diccionario de palabras
- Word Search II (múltiples palabras)
"""

from typing import List, Optional
from collections import defaultdict


class TrieNode:
    """Nodo básico de Trie."""

    def __init__(self):
        self.children = {}
        self.is_end = False
        self.word = None  # Opcional: almacenar la palabra completa


class Trie:
    """
    Trie básico para strings.
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Inserta una palabra en el Trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.word = word

    def search(self, word: str) -> bool:
        """Busca si la palabra exacta existe."""
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Verifica si existe alguna palabra con el prefijo."""
        return self._find_node(prefix) is not None

    def _find_node(self, prefix: str) -> Optional[TrieNode]:
        """Encuentra el nodo correspondiente al prefijo."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node


class TrieWithCount:
    """
    Trie con contador de prefijos.
    """

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node:
                node[char] = {'count': 0}
            node[char]['count'] += 1
            node = node[char]
        node['end'] = node.get('end', 0) + 1

    def count_words_equal_to(self, word: str) -> int:
        """Cuenta palabras exactamente iguales."""
        node = self.root
        for char in word:
            if char not in node:
                return 0
            node = node[char]
        return node.get('end', 0)

    def count_words_starting_with(self, prefix: str) -> int:
        """Cuenta palabras que empiezan con el prefijo."""
        node = self.root
        for char in prefix:
            if char not in node:
                return 0
            node = node[char]
        return node.get('count', 0)


# Ejemplo: Implement Trie (LeetCode 208)
class TrieLeetCode:
    """Implementación estándar de Trie."""

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            node = node.setdefault(char, {})
        node['$'] = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node:
                return False
            node = node[char]
        return '$' in node

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node:
                return False
            node = node[char]
        return True


# Ejemplo: Word Search II
def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    """
    Encuentra todas las palabras del diccionario en el tablero.
    """
    # Construir Trie
    trie = TrieNode()
    for word in words:
        node = trie
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word = word

    rows, cols = len(board), len(board[0])
    result = []

    def dfs(r, c, node):
        char = board[r][c]

        if char not in node.children:
            return

        next_node = node.children[char]

        if next_node.word:
            result.append(next_node.word)
            next_node.word = None  # Evitar duplicados

        board[r][c] = '#'  # Marcar visitado

        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                dfs(nr, nc, next_node)

        board[r][c] = char  # Backtrack

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie)

    return result


# Ejemplo: Design Add and Search Words Data Structure
class WordDictionary:
    """
    Diccionario que soporta búsqueda con wildcards.
    """

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            node = node.setdefault(char, {})
        node['$'] = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return '$' in node

            char = word[i]

            if char == '.':
                # Wildcard: probar todos los hijos
                for child in node:
                    if child != '$' and dfs(node[child], i + 1):
                        return True
                return False
            else:
                if char not in node:
                    return False
                return dfs(node[char], i + 1)

        return dfs(self.root, 0)


# Ejemplo: Replace Words
def replace_words(dictionary: List[str], sentence: str) -> str:
    """
    Reemplaza palabras con su raíz más corta del diccionario.
    """
    # Construir Trie con raíces
    trie = {}
    for root in dictionary:
        node = trie
        for char in root:
            node = node.setdefault(char, {})
        node['$'] = root

    def find_root(word):
        node = trie
        for char in word:
            if char not in node:
                return word
            node = node[char]
            if '$' in node:
                return node['$']
        return word

    return ' '.join(find_root(word) for word in sentence.split())


# Ejemplo: Longest Word in Dictionary
def longest_word(words: List[str]) -> str:
    """
    Encuentra la palabra más larga que puede construirse
    agregando una letra a la vez.
    """
    words.sort()
    trie = {'$'}  # String vacío es válido
    result = ''

    for word in words:
        if word[:-1] + '$' in trie:
            trie.add(word + '$')
            if len(word) > len(result):
                result = word

    return result


# Ejemplo de uso
if __name__ == "__main__":
    # Trie básico
    trie = Trie()
    trie.insert("apple")
    trie.insert("app")
    trie.insert("application")

    print("Trie operations:")
    print(f"  search('apple'): {trie.search('apple')}")
    print(f"  search('app'): {trie.search('app')}")
    print(f"  search('appl'): {trie.search('appl')}")
    print(f"  startsWith('app'): {trie.starts_with('app')}")

    # Word Search II
    board = [['o', 'a', 'a', 'n'],
             ['e', 't', 'a', 'e'],
             ['i', 'h', 'k', 'r'],
             ['i', 'f', 'l', 'v']]
    words = ["oath", "pea", "eat", "rain"]
    print(f"\nWord Search II: {find_words([row[:] for row in board], words)}")

    # Word Dictionary with wildcards
    wd = WordDictionary()
    wd.addWord("bad")
    wd.addWord("dad")
    wd.addWord("mad")
    print(f"\nWordDictionary:")
    print(f"  search('pad'): {wd.search('pad')}")
    print(f"  search('bad'): {wd.search('bad')}")
    print(f"  search('.ad'): {wd.search('.ad')}")
    print(f"  search('b..'): {wd.search('b..')}")

    # Replace Words
    dictionary = ["cat", "bat", "rat"]
    sentence = "the cattle was rattled by the battery"
    print(f"\nReplace words: {replace_words(dictionary, sentence)}")
