import heapq

# Distance matrix (change this according to your problem)
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(dist)
start = 0

def heuristic(visited):
    remaining = n - len(visited)
    # minimum edge in graph (simple admissible heuristic)
    min_edge = min(min(row) for row in dist if min(row) > 0)
    return remaining * min_edge

def astar_tsp():
    pq = []
    start_state = (0, (start,))  # (current_city, visited tuple)

    heapq.heappush(pq, (0, start_state))  # (f = g+h, state)
    parent = {}

    g_cost = {start_state: 0}

    while pq:
        f, (current, visited) = heapq.heappop(pq)

        # If all cities visited and returning to start is possible
        if len(visited) == n:
            return g_cost[(current, visited)] + dist[current][start], visited + (start,)

        for nxt in range(n):
            if nxt not in visited:
                new_visited = visited + (nxt,)
                new_g = g_cost[(current, visited)] + dist[current][nxt]

                new_state = (nxt, new_visited)

                h = heuristic(new_visited)
                f_new = new_g + h

                if new_state not in g_cost or new_g < g_cost[new_state]:
                    g_cost[new_state] = new_g
                    parent[new_state] = (current, visited)
                    heapq.heappush(pq, (f_new, new_state))

    return None
