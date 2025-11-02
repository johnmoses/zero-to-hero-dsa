# Bellman-Ford Algorithm - Python Example

def bellman_ford(V, edges, src):
    # Step 1: Initialize distances from src to all other vertices as INFINITE
    dist = [float('inf')] * V
    dist[src] = 0

    # Step 2: Relax all edges |V| - 1 times. A simple shortest 
    # path from src to any other vertex can have at-most |V| - 1 edges
    for _ in range(V - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Step 3: check for negative-weight cycles. The above step 
    # guarantees shortest distances if graph doesn't contain 
    # negative weight cycle. If we get a shorter path, then there
    # is a cycle.
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            print("Graph contains negative weight cycle")
            return None

    return dist

# Example usage:
# V = Number of vertices
V = 5 
# edges = list of edges, where each edge is a tuple of (u, v, w)
# u = source vertex, v = destination vertex, w = weight
edges = [
    (0, 1, -1),
    (0, 2, 4),
    (1, 2, 3),
    (1, 3, 2),
    (1, 4, 2),
    (3, 2, 5),
    (3, 1, 1),
    (4, 3, -3)
]
# src = source vertex
src = 0

distances = bellman_ford(V, edges, src)

if distances:
    print("Vertex   Distance from Source")
    for i, d in enumerate(distances):
        print(f"{i}\t {d}")
