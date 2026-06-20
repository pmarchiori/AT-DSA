import heapq

delivery_graph = {
    "Centro": {"Botafogo": 18, "Tijuca": 16, "Madureira": 34},
    "Botafogo": {"Copacabana": 10, "Ipanema": 14, "Centro": 20},
    "Copacabana": {"Ipanema": 9, "Botafogo": 12, "Centro": 28},
    "Ipanema": {"Copacabana": 10, "Botafogo": 16, "Barra": 30},
    "Tijuca": {"Centro": 18, "Madureira": 26, "Botafogo": 22},
    "Madureira": {"Tijuca": 30, "Centro": 35, "Jacarepagua": 28},
    "Jacarepagua": {"Barra": 18, "Madureira": 26},
    "Barra": {"Jacarepagua": 16, "Ipanema": 32, "Centro": 40}
}

def validate_graph():
    print("- Validação do Grafo:")
    print(f"Vizinhos de 'Centro': {delivery_graph['Centro']}")
    print(f"Vizinhos de 'Madureira': {delivery_graph['Madureira']}")

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    predecessors = {node: None for node in graph}
    priority_queue = [(0, start)]

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)
        if current_dist > distances[current_node]: continue

        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, predecessors

all_distances = {}
def precompute_all_paths(graph):
    for node in graph:
        dist, _ = dijkstra(graph, node)
        all_distances[node] = dist

def travel_cost(u, v):
    if u not in all_distances or v not in all_distances[u]:
        return float('inf')
    return all_distances[u][v]

def calculate_score(current_time, current_loc, delivery):
    dest, win_start, win_end, priority = delivery
    cost = travel_cost(current_loc, dest)
    
    arrival_time = current_time + cost
    wait_time = max(0, win_start - arrival_time)
    actual_delivery_time = arrival_time + wait_time
    penalty = max(0, actual_delivery_time - win_end)
    
    return (penalty, actual_delivery_time, -priority, dest)

def execute_route(start_hub, deliveries):
    current_time = 0
    current_loc = start_hub
    route = [start_hub]
    pending = deliveries.copy()
    late_deliveries = []
    
    print("\n- Log de Execução de Decisões")
    
    while pending:
        decision_heap = []
        for d in pending:
            score = calculate_score(current_time, current_loc, d)
            heapq.heappush(decision_heap, (score, d))
            
        best_score, chosen_delivery = heapq.heappop(decision_heap)
        dest, win_start, win_end, priority = chosen_delivery
        
        cost = travel_cost(current_loc, dest)
        arrival = current_time + cost
        wait = max(0, win_start - arrival)
        
        t_before = current_time
        current_time = arrival + wait
        
        status = "No prazo"
        if current_time > win_end:
            status = f"Atrasado ({current_time - win_end} min)"
            late_deliveries.append((dest, current_time, current_time - win_end))
            
        print(f"[{t_before:03d}m -> {current_time:03d}m] Escolhido: {dest:<12} | Custo: {cost:02d}m | Espera: {wait:02d}m | Janela: {win_start:03d}-{win_end:03d} | Status: {status}")
        
        current_loc = dest
        route.append(dest)
        pending.remove(chosen_delivery)
        
    cost_to_centro = travel_cost(current_loc, "Centro")
    cost_to_barra = travel_cost(current_loc, "Barra")
    
    if cost_to_centro <= cost_to_barra:
        return_hub, return_cost = "Centro", cost_to_centro
    else:
        return_hub, return_cost = "Barra", cost_to_barra
        
    current_time += return_cost
    route.append(return_hub)
    
    print("\n- Relatório final:")
    print(f"Rota Completa: {' -> '.join(route)}")
    print(f"Tempo Total: {current_time} minutos (Término às {9 + current_time//60:02d}:{current_time%60:02d})")
    print("Entregas Fora da Janela:")
    if not late_deliveries:
        print("   - Todas as entregas no prazo.")
    else:
        for bairro, chegada, atraso in late_deliveries:
            print(f"   - {bairro}: Chegada aos {chegada}m (Atraso de {atraso} minutos)")

if __name__ == "__main__":
    validate_graph()
    precompute_all_paths(delivery_graph)
    
    deliveries_list = [
        ("Copacabana", 10, 45, 4),
        ("Ipanema", 25, 75, 5),
        ("Tijuca", 15, 60, 3),
        ("Madureira", 60, 130, 3),
        ("Jacarepagua", 80, 150, 2),
        ("Botafogo", 20, 70, 2),
    ]
    
    hub_inicial = "Centro"
    execute_route(hub_inicial, deliveries_list)