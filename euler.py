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