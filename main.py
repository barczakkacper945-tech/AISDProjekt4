import sys
import random

def generate_hamiltonian(n, saturation_percent):
    adj_matrix = [[0] * n for _ in range(n)]
    nodes = list(range(n))
    random.shuffle(nodes)
    for i in range(n):
        u = nodes[i]
        v = nodes[(i + 1) % n]
        adj_matrix[u][v] = 1
        adj_matrix[v][u] = 1
    current_edges = n
    max_edges = (n * (n - 1)) // 2
    target_edges = int(max_edges * (saturation_percent / 100.0))
    attempts = 0
    while current_edges < target_edges and attempts < 10000:
        cycle = random.sample(range(n), 3)
        u, v, w = cycle[0], cycle[1], cycle[2]
        if adj_matrix[u][v] == 0 and adj_matrix[v][w] == 0 and adj_matrix[w][u] == 0:
            adj_matrix[u][v] = adj_matrix[v][u] = 1
            adj_matrix[v][w] = adj_matrix[w][v] = 1
            adj_matrix[w][u] = adj_matrix[u][w] = 1
            current_edges += 3
        attempts += 1
    return adj_matrix

def generate_non_hamiltonian(n, saturation_percent):
    sub_n = n - 1
    adj_matrix = [[0] * n for _ in range(n)]
    max_edges_total = (n * (n - 1)) // 2
    target_edges = int(max_edges_total * (saturation_percent / 100.0))
    max_sub_edges = (sub_n * (sub_n - 1)) // 2
    target_edges = min(target_edges, max_sub_edges)
    current_edges = 0
    while current_edges < target_edges:
        u = random.randint(0, sub_n - 1)
        v = random.randint(0, sub_n - 1)
        if u != v and adj_matrix[u][v] == 0:
            adj_matrix[u][v] = adj_matrix[v][u] = 1
            current_edges += 1
    return adj_matrix

def find_euler_cycle(adj_matrix):
    n = len(adj_matrix)
    adj = [row[:] for row in adj_matrix]
    for row in adj:
        if sum(row) % 2 != 0:
            return None
    start_node = 0
    for i in range(n):
        if sum(adj[i]) > 0:
            start_node = i
            break
    stack = [start_node]
    path = []
    while stack:
        v = stack[-1]
        has_neighbor = False
        for u in range(n):
            if adj[v][u] == 1:
                adj[v][u] = 0
                adj[u][v] = 0
                stack.append(u)
                has_neighbor = True
                break
        if not has_neighbor:
            path.append(stack.pop())
    for row in adj:
        if sum(row) > 0:
            return None
    return path[::-1]

def find_hamilton_cycle(adj_matrix):
    n = len(adj_matrix)
    path = [-1] * n
    path[0] = 0
    def is_valid(v, pos):
        if adj_matrix[path[pos - 1]][v] == 0:
            return False
        if v in path:
            return False
        return True
    def backtrack(pos):
        if pos == n:
            if adj_matrix[path[pos - 1]][path[0]] == 1:
                return True
            return False 
        for v in range(1, n):
            if is_valid(v, pos):
                path[pos] = v
                if backtrack(pos + 1):
                    return True
                path[pos] = -1
        return False
    if backtrack(1):
        return path + [path[0]]
    return None

def print_graph(adj_matrix):
    for row in adj_matrix:
        print(" ".join(map(str, row)))

def main():
    if len(sys.argv) < 2:
        print("Błąd: Uruchom z argumentem --hamilton lub --non-hamilton")
        sys.exit(1)
    
    mode = sys.argv[1]
    
    if mode == "--hamilton":
        try:
            nodes = int(input("nodes> "))
            saturation = int(input("saturation> "))
            if nodes <= 10:
                print("Ilość wierzchołków musi być większa niż 10 [cite: 20]")
                return
            print(f"\nGenerowanie grafu Hamiltona ({nodes} węzłów, {saturation}% nasycenia)...")
            graph = generate_hamiltonian(nodes, saturation)
            print("\nMacierz sąsiedztwa:")
            print_graph(graph)
            print("\nSzukanie cyklu Eulera...")
            euler = find_euler_cycle(graph)
            print("Cykl Eulera:", euler if euler else "Brak")
            print("\nSzukanie cyklu Hamiltona...")
            hamilton = find_hamilton_cycle(graph)
            print("Cykl Hamiltona:", hamilton if hamilton else "Brak")
        except ValueError:
            print("Wprowadzono niepoprawne dane.")

    elif mode == "--non-hamilton":
        try:
            nodes = int(input("nodes> "))
            print(f"\nGenerowanie grafu Nie-Hamiltonowskiego ({nodes} węzłów, 50% nasycenia)...")
            graph = generate_non_hamiltonian(nodes, 50)
            print("\nMacierz sąsiedztwa:")
            print_graph(graph)
            print("\nSzukanie cyklu Hamiltona (oczekiwany brak)...")
            hamilton = find_hamilton_cycle(graph)
            print("Cykl Hamiltona:", hamilton if hamilton else "Brak")
        except ValueError:
            print("Wprowadzono niepoprawne dane.")
    else:
        print("Błąd: Nieznany argument. Użyj --hamilton lub --non-hamilton")

if __name__ == "__main__":
    sys.setrecursionlimit(2000)
    main()