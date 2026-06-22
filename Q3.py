def find_safe_route(graph, start, end, blocked_nodes):
    n = len(graph)

    if start in blocked_nodes or end in blocked_nodes:
        return ([], -1)

    dist = [float('inf')] * n
    dist[start] = 0
    prev = [-1] * n
    visited = set()

    while True:
        # Manually pick the unvisited node with smallest distance
        curr_node = -1
        curr_dist = float('inf')
        for i in range(n):
            if i not in visited and dist[i] < curr_dist:
                curr_dist = dist[i]
                curr_node = i

        # No reachable unvisited node left
        if curr_node == -1 or curr_node == end:
            break

        visited.add(curr_node)

        # Explore neighbours
        for neighbour in range(n):
            if graph[curr_node][neighbour] == 0:
                continue              # No direct path
            if neighbour in blocked_nodes:
                continue              # Skip blocked nodes

            new_dist = curr_dist + graph[curr_node][neighbour]
            if new_dist < dist[neighbour]:
                dist[neighbour] = new_dist
                prev[neighbour] = curr_node

    if dist[end] == float('inf'):
        return ([], -1)

    # Reconstruct path
    path = []
    node = end
    while node != -1:
        path.append(node)
        node = prev[node]
    path.reverse()

    return (path, dist[end])

# Testing
# graph = [
#     [0, 5, 0, 8, 0],
#     [5, 0, 3, 0, 0],
#     [0, 3, 0, 2, 7],
#     [8, 0, 2, 0, 4],
#     [0, 0, 7, 4, 0]
# ]

# print(find_safe_route(graph, 0, 4, [3]))    # shortest path will be 0 - 1 - 2 - 4