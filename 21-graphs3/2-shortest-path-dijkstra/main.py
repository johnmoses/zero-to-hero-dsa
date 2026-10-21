"""
Dijkstra's Shortest Path — rebuild-it-cold walkthrough.

PATTERN:     greedy + min-heap. Always expand the closest not-yet-finalized node; its
             shortest distance is settled the moment it leaves the heap.
WHEN TO USE: single-source shortest paths with NON-NEGATIVE edge weights. Signal:
             "shortest/cheapest path", weighted edges, no negatives. (Negatives -> Bellman-Ford.)

PROBLEM: return shortest distances from `start` to every node (adjacency list of
  (neighbor, weight)).
  A->B(1),A->C(4),B->C(2),B->D(5),C->D(1) from A -> {A:0,B:1,C:3,D:4}

KEY IDEA: a heap of (dist, node) hands you the globally nearest frontier node each
  pop. Finalize it, then relax its edges (improve a neighbor's best-known distance and
  push it). A stale heap entry is skipped by the `dist > distances[node]` guard. O(E log V).
"""

import heapq


def dijkstra(graph, start):
    distances = {v: float("inf") for v in graph}
    distances[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > distances[node]:
            continue                      # stale entry, already improved
        for neighbor, weight in graph[node]:
            nd = d + weight
            if nd < distances[neighbor]:
                distances[neighbor] = nd  # relax
                heapq.heappush(heap, (nd, neighbor))
    return distances


if __name__ == "__main__":
    g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": []}
    assert dijkstra(g, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}   # A->B->C->D beats direct
    assert dijkstra({"A": []}, "A") == {"A": 0}                   # lone node
    # unreachable node keeps infinity
    assert dijkstra({"A": [("B", 2)], "B": [], "C": []}, "A") == {"A": 0, "B": 2, "C": float("inf")}
    # pick the cheaper of two routes
    assert dijkstra({"A": [("B", 10), ("C", 1)], "C": [("B", 1)], "B": []}, "A") == {"A": 0, "B": 2, "C": 1}
    print("Dijkstra's Shortest Path: all asserts passed")
