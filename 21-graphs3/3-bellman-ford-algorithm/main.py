"""
Bellman-Ford Shortest Path — rebuild-it-cold walkthrough.

PATTERN:     edge relaxation repeated V-1 times. Unlike Dijkstra it tolerates NEGATIVE
             edges and can detect negative cycles.
WHEN TO USE: single-source shortest paths when weights may be negative, or you must
             report a negative cycle. Signal: "negative edges", "detect negative cycle",
             "at most k edges". Slower than Dijkstra: O(V*E).

PROBLEM: distances from `src`; return None if a negative-weight cycle is reachable.
  V=5 with a path 0->1(-1)->... settles to [0,-1,2,-2,1].

KEY IDEA: a shortest path uses at most V-1 edges, so relaxing EVERY edge V-1 times is
  enough to propagate the best distances. One extra relaxation pass that still improves
  something proves a negative cycle exists (distances would otherwise be stable).
"""


def bellman_ford(V, edges, src):
    dist = [float("inf")] * V
    dist[src] = 0
    for _ in range(V - 1):                 # V-1 full relaxation passes
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    for u, v, w in edges:                  # one more pass: any improvement = neg cycle
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None
    return dist


if __name__ == "__main__":
    edges = [(0, 1, -1), (0, 2, 4), (1, 2, 3), (1, 3, 2),
             (1, 4, 2), (3, 2, 5), (3, 1, 1), (4, 3, -3)]
    assert bellman_ford(5, edges, 0) == [0, -1, 2, -2, 1]

    assert bellman_ford(3, [(0, 1, 5), (1, 2, 3)], 0) == [0, 5, 8]   # simple chain
    assert bellman_ford(2, [], 0) == [0, float("inf")]               # unreachable node

    # negative cycle 0->1(1), 1->0(-2): total -1 per loop
    assert bellman_ford(2, [(0, 1, 1), (1, 0, -2)], 0) is None
    print("Bellman-Ford Shortest Path: all asserts passed")
