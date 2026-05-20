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