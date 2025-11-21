import heapq

def astar(start, goal, graph, heuristic):
    # Priority queue (f, g, node, path)
    pq = [(0, 0, start, [start])]
    visited = set()

    while pq:
        f, g, node, path = heapq.heappop(pq)

        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path, g

        for neighbor, cost in graph[node]:
            new_g = g + cost
            new_f = new_g + heuristic(neighbor, goal)
            heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))

    return None, float("inf")


# Graph (Node -> List of (Neighbor, Cost))
graph = {
    'A': [('B', 6), ('D', 1)],
    'B': [('A', 6), ('C', 5), ('D', 2)],
    'C': [('B', 5), ('D', 3)],
    'D': [('A', 1), ('B', 2), ('C', 3)]
}

# Heuristic (straight-line distance)
def heuristic(a, b):
    # You can hardcode based on question or return 0 if not given
    h = {
        ('A','C'): 5, ('B','C'): 3, ('D','C'): 2,
        ('C','A'): 5, ('C','B'): 3, ('C','D'): 2,
        # default
    }
    return h.get((a, b), 0)

path, cost = astar('A', 'C', graph, heuristic)
print("Path:", path)
print("Cost:", cost)
