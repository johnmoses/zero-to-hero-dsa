"""
Bipartite Check (2-coloring) — rebuild-it-cold walkthrough.

PATTERN:     BFS/DFS 2-coloring. A graph is bipartite iff you can color it with two
             colors so no edge joins same-colored nodes (equivalently: no odd cycle).
WHEN TO USE: "can these be split into two groups with all conflicts across groups?"
             Signal: team/side assignment, conflict graphs, "possible bipartition".

PROBLEM: return True iff the undirected graph is 2-colorable.
  square 0-1-2-3-0 -> True        triangle 0-1-2-0 -> False

KEY IDEA: BFS from each uncolored node, coloring it 0 and every neighbor the opposite
  color. If a neighbor is already colored the SAME as the current node, an edge joins
  equal colors -> not bipartite. Looping over all nodes handles disconnected pieces.
"""

from collections import deque


def is_bipartite(graph):
    color = {}
    for start in graph:
        if start in color:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in color:
                    color[v] = 1 - color[u]   # opposite side
                    queue.append(v)
                elif color[v] == color[u]:
                    return False              # same-colored edge -> odd cycle
    return True


if __name__ == "__main__":
    square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    assert is_bipartite(square) is True            # even cycle
    triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    assert is_bipartite(triangle) is False         # odd cycle
    assert is_bipartite({0: [], 1: [], 2: []}) is True   # no edges
    assert is_bipartite({0: [1], 1: [0]}) is True        # single edge
    # two components, one of them an odd cycle -> whole graph fails
    assert is_bipartite({0: [1], 1: [0], 2: [3, 4], 3: [2, 4], 4: [2, 3]}) is False
    print("Bipartite Check (2-coloring): all asserts passed")
