from trie_node import TrieNode
from fixed_min_heap import FixedMinHeap

class BuscadorPrefixo:
    def __init__(self):
        self.root = TrieNode()

    # insere um termo na Trie 
    def inserir_termo(self, term: str, weight: int):
        current = self.root
        for char in term:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
            
        current.is_end = True
        
        if weight > current.weight:
            current.weight = weight
            
        current.word = term
        print(f'Termo "{term}" inserido com peso {current.weight}.')

    # sugere os Top K termos baseados em um prefixo
    def sugerir_top_k(self, prefixo: str, k: int) -> list:
        current = self.root
        
        for char in prefixo:
            if char not in current.children:
                return [] 
            current = current.children[char]
            
        heap = FixedMinHeap(k)
        
        def _dfs(node):
            if node.is_end:
                heap.insert(node.word, node.weight)
                
            for char, child_node in node.children.items():
                _dfs(child_node)
                
        _dfs(current)
        
        return heap.get_sorted_items()