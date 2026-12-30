"""
Dijkstra's Shortest Path — rebuild-it-cold walkthrough.

SCENARIO:    A delivery app needs the fastest route from the depot to every address in a city
             grid of 2,500 intersections, where each road has its own travel time. Re-checking
             every road until no time improves repeats work on roads that are already settled;
             Dijkstra settles the nearest intersection each step with a heap and never revisits it.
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


def scenario_demo():
    """Real-world scenario: fastest routes from a depot across a 2,500-intersection city grid."""
    import random
    rng = random.Random(16)
    side = 50
    n = side * side
    graph = {i: [] for i in range(n)}
    for r in range(side):
        for c in range(side):
            i = r * side + c
            for dr, dc in ((0, 1), (1, 0)):
                rr, cc = r + dr, c + dc
                if rr < side and cc < side:
                    j = rr * side + cc
                    minutes = rng.randint(1, 9)
                    graph[i].append((j, minutes))
                    graph[j].append((i, minutes))
    roads = [(u, v, w) for u in graph for v, w in graph[u]]
    rng.shuffle(roads)                                       # roads arrive in no useful order

    best, naive_checks, passes, changed = [float("inf")] * n, 0, 0, True
    best[0] = 0
    while changed:                                           # obvious approach: relax every road until stable
        changed, passes = False, passes + 1
        for u, v, w in roads:
            naive_checks += 1
            if best[u] + w < best[v]:
                best[v] = best[u] + w
                changed = True

    heap_ops = {"count": 0}
    real_push, real_pop = heapq.heappush, heapq.heappop

    def counting_push(h, item):
        heap_ops["count"] += 1
        real_push(h, item)

    def counting_pop(h):
        heap_ops["count"] += 1
        return real_pop(h)

    heapq.heappush, heapq.heappop = counting_push, counting_pop
    try:
        fast = dijkstra(graph, 0)
    finally:
        heapq.heappush, heapq.heappop = real_push, real_pop
    assert [fast[i] for i in range(n)] == best               # same answer
    assert naive_checks > 5 * heap_ops["count"]
    print(f"measured: re-check checks = {naive_checks:,} over {passes} passes | Dijkstra heap operations = {heap_ops['count']:,}")
    return {"n": n, "roads": len(roads), "passes": passes, "naive": naive_checks, "pattern": heap_ops["count"]}


if __name__ == "__main__":
    g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": []}
    assert dijkstra(g, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}   # A->B->C->D beats direct
    assert dijkstra({"A": []}, "A") == {"A": 0}                   # lone node
    # unreachable node keeps infinity
    assert dijkstra({"A": [("B", 2)], "B": [], "C": []}, "A") == {"A": 0, "B": 2, "C": float("inf")}
    # pick the cheaper of two routes
    assert dijkstra({"A": [("B", 10), ("C", 1)], "C": [("B", 1)], "B": []}, "A") == {"A": 0, "B": 2, "C": 1}
    scenario_demo()
    print("Dijkstra's Shortest Path: all asserts passed")
