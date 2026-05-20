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