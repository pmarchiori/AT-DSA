from graph import DirectedGraph
from bfs_dfs import map_failure_radius_bfs, find_deepest_chain_dfs

def build_microservices_graph():
    g = DirectedGraph()
    
    microservices_network = {
        "Auth": ["Gateway", "Billing"],
        "Gateway": ["Frontend", "MobileApp"],
        "Billing": ["Notification", "Analytics"],
        "Frontend": ["CacheUI"],
        "MobileApp": ["CacheUI", "Logger"],
        "Notification": ["Logger"],
        "Analytics": [],
        "CacheUI": [],
        "Logger": []
    }
    
    for service, dependencies in microservices_network.items():
        g.add_node(service) 
        for downstream_service in dependencies:
            g.add_edge(service, downstream_service)
            
    return g

def main():
    graph = build_microservices_graph()
    
    print("Lista de Adjacência:")
    graph.print_graph()
    
    # simulação da queda do serviço 
    start_node = "Auth"
    
    print(f"\nOrdem de Mitigação Imediata (BFS) partindo de '{start_node}':")
    bfs_result = map_failure_radius_bfs(graph, start_node)
    print(f"Resultado: {bfs_result}")
    
    print(f"\nCaminho Crítico de Dependência (DFS) partindo de '{start_node}':")
    dfs_result = find_deepest_chain_dfs(graph, start_node)
    print(f"{dfs_result}")

if __name__ == "__main__":
    main()