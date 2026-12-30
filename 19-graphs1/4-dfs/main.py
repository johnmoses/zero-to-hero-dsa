"""
Depth-First Search (DFS) — rebuild-it-cold walkthrough.

SCENARIO:    Service A fails. Which other services depend on it, directly or through a chain?
             Re-scanning the whole dependency list until nothing new is marked takes many
             passes when the chain is long; a depth-first walk follows each dependency once.
PATTERN:     DFS — go as deep as possible down one path before backtracking, using a
             `visited` set so cycles don't trap you. Natural fit for recursion.
WHEN TO USE: explore/flood a graph or grid, enumerate paths, detect cycles, count
             connected components, topological order. Signal: "visit everything
             reachable", "all paths", "islands/regions".

PROBLEM: return the order DFS visits nodes from `start` (neighbors in list order).
  A->[B,C], B->[D], C->[D], D->[]  from "A"  ->  [A, B, D, C]

KEY IDEA: visit a node, then recurse into each unvisited neighbor to its full depth
  before moving to the next. `visited` guarantees each node is processed once -> O(V+E).
"""


def dfs(graph, start):
    visited = set()
    order = []

    def walk(node):
        visited.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                walk(neighbor)  # dive deep before trying the next neighbor

    walk(start)
    return order


def scenario_demo():
    """Real-world scenario: which services are affected when one fails."""
    import sys
    n = 2000
    # A dependency chain: service i is called by service i + 1. The edge list is stored in
    # reverse order (a typical accident of how configs are written).
    edges = [(i, i + 1) for i in range(n - 1)][::-1]
    graph = {i: [i + 1] for i in range(n - 1)}
    graph[n - 1] = []

    affected, naive_ops, changed = {0}, 0, True              # obvious approach: rescan until stable
    while changed:
        changed = False
        for u, v in edges:
            naive_ops += 1
            if u in affected and v not in affected:
                affected.add(v)
                changed = True

    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(10_000)                            # the chain is deeper than Python's default
    try:
        reached = dfs(graph, 0)
    finally:
        sys.setrecursionlimit(old_limit)
    assert set(reached) == affected == set(range(n))         # same answer
    visits = len(reached) + len(edges)                       # each node and each edge once
    assert naive_ops > 100 * visits
    print(f"measured: rescanning checks = {naive_ops:,} | DFS visits = {visits:,}")
    return {"n": n, "naive": naive_ops, "pattern": visits}


if __name__ == "__main__":
    g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert dfs(g, "A") == ["A", "B", "D", "C"]       # depth-first order
    assert dfs({"A": []}, "A") == ["A"]              # lone node
    assert dfs({"A": ["A"]}, "A") == ["A"]           # self-loop, visited guards it
    # cycle A<->B: still terminates, each node once
    assert dfs({"A": ["B"], "B": ["A"]}, "A") == ["A", "B"]
    # a deeper chain
    assert dfs({1: [2], 2: [3], 3: [4], 4: []}, 1) == [1, 2, 3, 4]
    scenario_demo()
    print("Depth-First Search (DFS): all asserts passed")
