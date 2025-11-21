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

def heuristic(a, b):
    # Manhattan distance
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

graph = {}

# Create neighbors for a 5x5 grid
for i in range(5):
    for j in range(5):
        neighbors = []
        for di, dj in [(1,0),(-1,0),(0,1),(0,-1)]:
            ni, nj = i+di, j+dj
            if 0 <= ni < 5 and 0 <= nj < 5:
                neighbors.append(((ni,nj), 1))
        graph[(i,j)] = neighbors

start = (0,0)
goal = (4,4)

path, cost = astar(start, goal, graph, heuristic)
print("Path:", path)
print("Cost:", cost)
