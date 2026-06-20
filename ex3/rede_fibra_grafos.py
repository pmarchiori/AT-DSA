class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}

    # encontra o grupo ao qual a cidade pertence
    def find(self, item):
        if self.parent[item] == item:
            return item
        self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    # une dois grupos de cidades caso ainda não estejam conectados
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x != root_y:
            if self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            elif self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1


class FiberGraph:
    def __init__(self):
        self.vertices = set() 
        self.edges = []       

    # adiciona as cidades e a conexão entre elas no grafo
    def add_edge(self, u, v, weight):
        self.vertices.add(u)
        self.vertices.add(v)
        self.edges.append((weight, u, v))

    # algoritmo de Kruskal
    def get_constrained_mst(self, ignored_edge=None):
        uf = UnionFind(self.vertices)
        degrees = {v: 0 for v in self.vertices}
        
        mst = []
        total_cost = 0

        sorted_edges = sorted(self.edges, key=lambda x: x[0])

        for weight, u, v in sorted_edges:
            if ignored_edge and (ignored_edge == (u, v) or ignored_edge == (v, u)):
                continue

            limit_u = 4 if u == "Madrid" else 3
            limit_v = 4 if v == "Madrid" else 3

            if degrees[u] < limit_u and degrees[v] < limit_v:
                if uf.find(u) != uf.find(v):
                    uf.union(u, v)
                    mst.append((u, v, weight))
                    total_cost += weight
                    degrees[u] += 1
                    degrees[v] += 1

        return mst, total_cost

    # analisa qual cabo rompido causaria o maior prejuízo para a rede
    def analyze_resilience(self, main_mst, main_cost):
        critical_edge = None
        backup_edge = None
        max_impact = -1
        new_system_cost = 0

        original_links = {tuple(sorted([u, v])) for u, v, _ in main_mst}

        for u, v, weight in main_mst:
            new_mst, new_cost = self.get_constrained_mst(ignored_edge=(u, v))

            if len(new_mst) == len(self.vertices) - 1:
                impact = new_cost - main_cost
                
                if impact > max_impact:
                    max_impact = impact
                    critical_edge = (u, v, weight)
                    new_system_cost = new_cost
                    
                    for nu, nv, nw in new_mst:
                        if tuple(sorted([nu, nv])) not in original_links:
                            backup_edge = (nu, nv, nw)
                            break 

        return critical_edge, backup_edge, max_impact, new_system_cost


def main():
    graph = FiberGraph()

    # extração dos dados do mapa da imagem
    map_connections = [
        ("Coruña", "Vigo", 171), ("Coruña", "Valladolid", 455),
        ("Vigo", "Valladolid", 356), ("Oviedo", "Bilbao", 304),
        ("Bilbao", "Valladolid", 280), ("Bilbao", "Madrid", 395),
        ("Bilbao", "Zaragoza", 324), ("Zaragoza", "Barcelona", 296),
        ("Zaragoza", "Madrid", 325), ("Gerona", "Barcelona", 100),
        ("Barcelona", "Valencia", 349), ("Valladolid", "Madrid", 193),
        ("Madrid", "Badajoz", 403), ("Madrid", "Jaén", 335),
        ("Madrid", "Albacete", 251), ("Albacete", "Valencia", 191),
        ("Albacete", "Murcia", 150), ("Valencia", "Murcia", 241),
        ("Jaén", "Sevilla", 242), ("Jaén", "Granada", 99),
        ("Sevilla", "Cádiz", 125), ("Sevilla", "Granada", 256),
        ("Granada", "Murcia", 278)
    ]

    for u, v, weight in map_connections:
        graph.add_edge(u, v, weight)

    main_mst, main_cost = graph.get_constrained_mst()
    
    print(f"Custo Total Mínimo: {main_cost}")
    print("Links selecionados:")
    for u, v, w in main_mst:
        print(f" {u} <-> {v} - Custo: {w}")

    critical, backup, impact, new_cost = graph.analyze_resilience(main_mst, main_cost)
    
    print("\nAnálise de Resiliência")
    if critical:
        print(f"Aresta mais crítica: {critical[0]} <-> {critical[1]} (Custo original: {critical[2]})")
        print(f"Impacto na falha (aumento do custo): +{impact}")
        print(f"Link de backup sugerido: {backup[0]} <-> {backup[1]} - Custo: {backup[2]}")
        print(f"Novo custo total do sistema operando com backup: {new_cost}")
    else:
        print("Não foi encontrada nenhuma aresta crítica com alternativa válida.")

if __name__ == "__main__":
    main()