"""
Depth-First Search (DFS) — rebuild-it-cold walkthrough.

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


if __name__ == "__main__":
    g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert dfs(g, "A") == ["A", "B", "D", "C"]       # depth-first order
    assert dfs({"A": []}, "A") == ["A"]              # lone node
    assert dfs({"A": ["A"]}, "A") == ["A"]           # self-loop, visited guards it
    # cycle A<->B: still terminates, each node once
    assert dfs({"A": ["B"], "B": ["A"]}, "A") == ["A", "B"]
    # a deeper chain
    assert dfs({1: [2], 2: [3], 3: [4], 4: []}, 1) == [1, 2, 3, 4]
    print("Depth-First Search (DFS): all asserts passed")
