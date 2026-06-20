class TrieNode:
    # inicializa um nó da Trie
    def __init__(self):
        # dicionário onde a chave é um caractere
        # e o valor é outro TrieNode
        self.children = {}
        # indica se o nó representa o final de uma palavra
        self.is_end = False
        # peso associado à palavra
        self.weight = 0
        # armazena a palavra completa no nó final
        self.word = ""

