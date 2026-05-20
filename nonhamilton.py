import random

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