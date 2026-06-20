from agendador_otimizado import AgendadorOtimizado

def main():
    scheduler = AgendadorOtimizado()

    # carga inicial de tarefas
    tasks = [
        ("T1", 15, "Python"),
        ("T2", 8, "Java"),
        ("T3", 22, "Docker"),
        ("T4", 5, "Java"),
        ("T5", 12, "Python"),
        ("T6", 18, "Docker"),
        ("T7", 4, "C++")
    ]

    for task in tasks:
        scheduler.adicionar_tarefa(*task)

    current_technology = None
    penalty = 5

    print("\nIniciando execução das tarefas")
    print("--------------------------------\n")

    while scheduler.heap.size() > 0:
        current_technology = scheduler.executar_proxima(
            current_technology,
            penalty
        )
        
        print(f"Tecnologia atual: {current_technology}\n")

if __name__ == "__main__":
    main()