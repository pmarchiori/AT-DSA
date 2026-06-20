from binary_heap import BinaryMinHeap


class AgendadorOtimizado:
    # inicializa o agendador com uma min heap vazia
    def __init__(self):
        self.heap = BinaryMinHeap()

    # adiciona uma nova tarefa ao sistema
    def adicionar_tarefa(self, task_id, time, technology):

        # a prioridade inicial é sempre o tempo de execução
        task = {
            "id": task_id,
            "time": time,
            "technology": technology,
            "priority": time
        }

        print(f"Adicionando tarefa {task_id}")
        self.heap.insert(task)

    # executa a próxima tarefa
    def executar_proxima(self, current_technology, penalty):

        while self.heap.size() > 0:

            # remove a tarefa com menor prioridade
            task = self.heap.extract_min()

            # calcula a prioridade 
            if (
                current_technology is None or
                task["technology"] == current_technology
            ):
                correct_priority = task["time"]
            else:
                correct_priority = task["time"] + penalty

            # se a prioridade mudou, atualiza e reinsere na heap
            if correct_priority != task["priority"]:
                print(
                    f"Atualizando prioridade da tarefa "
                    f"{task['id']} para {correct_priority}"
                )

                task["priority"] = correct_priority
                self.heap.insert(task)

            else:
                print(f"\nExecutando tarefa {task['id']}")
                return task["technology"]

        return current_technology