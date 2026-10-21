"""
Minimum Spanning Tree (Prim's) — rebuild-it-cold walkthrough.

PATTERN:     greedy + min-heap over a growing tree. Repeatedly pull the cheapest edge
             that reaches a NEW vertex until every vertex is connected.
WHEN TO USE: connect all nodes at minimum total cost (network/road/cable layout).
             Signal: "minimum cost to connect everything", weighted undirected graph,
             "spanning tree".

PROBLEM: return the total weight of an MST of a connected, weighted, undirected graph
  (adjacency list of (neighbor, weight)).
  5-node sample graph -> 16

KEY IDEA: grow a tree from any start vertex. A heap holds candidate crossing edges
  (weight, vertex). Pop the lightest; if its vertex is new, add it and push its edges.
  Skip edges to already-included vertices. The lightest crossing edge is always safe
  to take (cut property). O(E log V).
"""

import heapq


def prim_mst_weight(graph):
    start = next(iter(graph))
    in_tree = set()
    heap = [(0, start)]   # (edge weight to reach this vertex, vertex)
    total = 0
    while heap and len(in_tree) < len(graph):
        weight, vertex = heapq.heappop(heap)
        if vertex in in_tree:
            continue       # already connected via a cheaper edge
        in_tree.add(vertex)
        total += weight
        for neighbor, w in graph[vertex]:
            if neighbor not in in_tree:
                heapq.heappush(heap, (w, neighbor))
    return total


if __name__ == "__main__":
    graph = {
        0: [(1, 2), (3, 6)],
        1: [(0, 2), (2, 3), (3, 8), (4, 5)],
        2: [(1, 3), (4, 7)],
        3: [(0, 6), (1, 8)],
        4: [(1, 5), (2, 7)],
    }
    assert prim_mst_weight(graph) == 16          # 2 + 3 + 6 + 5

    assert prim_mst_weight({0: []}) == 0         # single vertex
    # triangle: pick the two lightest edges (1 + 2)
    assert prim_mst_weight({0: [(1, 1), (2, 3)], 1: [(0, 1), (2, 2)], 2: [(0, 3), (1, 2)]}) == 3
    print("Minimum Spanning Tree (Prim's): all asserts passed")
