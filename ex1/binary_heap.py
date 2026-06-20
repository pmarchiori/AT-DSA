class BinaryMinHeap:
    def __init__(self):
        self._heap = []
        self.swaps = 0

    def _get_parent_index(self, index):
        return (index - 1) // 2

    def _get_left_child_index(self, index):
        return 2 * index + 1

    def _get_right_child_index(self, index):
        return 2 * index + 2

    def _swap(self, i, j):
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]
        self.swaps += 1

    def size(self):
        return len(self._heap)

    # move um elemento para cima até restaurar a propriedade da min heap
    def _sift_up(self, index):
        parent_index = self._get_parent_index(index)
        while (
            index > 0 and
            self._heap[index]["priority"] < self._heap[parent_index]["priority"]
        ):

            print(f"Sift-up: Trocando [{self._heap[index]['id']}] com [{self._heap[parent_index]['id']}]")
            self._swap(index, parent_index)
            index = parent_index
            parent_index = self._get_parent_index(index)

    # insere um novo elemento na heap
    def insert(self, task):
        print(f"\nInserindo tarefa: {task['id']}")
        self._heap.append(task)
        self._sift_up(self.size() - 1)

        print("Estado atual da Heap:")
        print(self._heap)

    # move um elemento para baixo até restaurar a propriedade da min heap
    def _sift_down(self, index):
        size = self.size()
        while True:
            smallest_index = index

            left_index = self._get_left_child_index(index)
            right_index = self._get_right_child_index(index)

            if (
                left_index < size and
                self._heap[left_index]["priority"] < self._heap[smallest_index]["priority"]
            ):
                smallest_index = left_index

            if (
                right_index < size and
                self._heap[right_index]["priority"] < self._heap[smallest_index]["priority"]
            ):
                smallest_index = right_index

            if smallest_index != index:
                print(
                    f"Sift-down: Trocando [{self._heap[index]['id']}] "
                    f"com [{self._heap[smallest_index]['id']}]"
                )
                self._swap(index, smallest_index)
                index = smallest_index
            else:
                break

    # remove e retorna o menor elemento da heap
    def extract_min(self):
        if self.size() == 0:
            print("Heap vazia.")
            return None

        if self.size() == 1:
            return self._heap.pop()

        min_value = self._heap[0]
        last_element = self._heap.pop()
        self._heap[0] = last_element

        print(f"\nExtraindo tarefa [{min_value['id']}]")
        self._sift_down(0)

        return min_value

    # exibe o conteúdo da heap
    def show(self):
        print(self._heap)