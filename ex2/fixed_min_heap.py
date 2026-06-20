class FixedMinHeap:
    def __init__(self, capacity):
        self.capacity = capacity
        self.heap = []

    # retorna a quantidade de elementos
    def size(self):
        return len(self.heap)

    def _is_smaller(self, item1, item2):
        w1, word1 = item1
        w2, word2 = item2
        if w1 == w2:
            return word1 > word2
        return w1 < w2

    def _sift_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self._is_smaller(self.heap[index], self.heap[parent]):
            # Troca com o pai
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._sift_up(parent)

    def _sift_down(self, index):
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < self.size() and self._is_smaller(self.heap[left], self.heap[smallest]):
            smallest = left
        if right < self.size() and self._is_smaller(self.heap[right], self.heap[smallest]):
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._sift_down(smallest)

    # insere um elemento na heap
    def insert(self, word, weight):
        if self.capacity <= 0:
            return
            
        item = (weight, word)
        
        if self.size() < self.capacity:
            self.heap.append(item)
            self._sift_up(self.size() - 1)
        else:
            if self._is_smaller(self.heap[0], item):
                self.heap[0] = item
                self._sift_down(0)

    # remove o menor elemento 
    def extract_min(self):
        if self.size() == 0:
            return None
        min_item = self.heap[0]
        last_item = self.heap.pop()
        if self.size() > 0:
            self.heap[0] = last_item
            self._sift_down(0)
        return min_item

    # retorna os elementos ordenados 
    def get_sorted_items(self):
        # ordena do maior peso para o menor e ordem lexicografica em caso de empate
        sorted_items = sorted(self.heap, key=lambda x: (-x[0], x[1]))
        return [item[1] for item in sorted_items]