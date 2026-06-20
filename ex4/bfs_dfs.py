from collections import deque

def map_failure_radius_bfs(graph, start):
    # retorna a lista de nós visitados em ordem BFS.
    visited = set()
    queue = deque([start])
    traversal_order = []
    
    visited.add(start)
    
    while queue:
        vertex = queue.popleft()
        traversal_order.append(vertex)
        
        for neighbor in graph.adjacency_list.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
    return traversal_order

def find_deepest_chain_dfs(graph, current, visited=None, path=None):
    #encontra o caminho linear mais profundo antes do primeiro backtrack (DFS).
    if visited is None:
        visited = set()
    if path is None:
        path = []
        
    visited.add(current)
    path.append(current)
    
    for neighbor in graph.adjacency_list.get(current, []):
        if neighbor not in visited:
            find_deepest_chain_dfs(graph, neighbor, visited, path)
            break
            
    return path