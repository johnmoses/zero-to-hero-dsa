"""
Breadth-First Search (BFS) — rebuild-it-cold walkthrough.

PATTERN:     BFS — explore a graph in rings of increasing distance using a FIFO queue.
             Because it reaches every node by the fewest edges first, it gives
             shortest paths in an UNWEIGHTED graph.
WHEN TO USE: "fewest steps/moves", shortest path with equal-weight edges, level-order
             traversal, nearest-X problems. Signal words: "minimum number of steps",
             "shortest", "level by level".

PROBLEM: return the shortest-path distance (in edges) from `start` to every
  reachable node.
  A->[B,C], B->[D], C->[D], D->[]  from "A"  ->  {A:0, B:1, C:1, D:2}

KEY IDEA: a queue processes nodes in the order discovered. The first time BFS reaches
  a node is necessarily via a shortest path, so record dist[node] = dist[parent] + 1
  and never update it again. O(V+E).
"""

from collections import deque


def bfs_distances(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()          # FIFO: nearest nodes come out first
        for neighbor in graph.get(node, []):
            if neighbor not in dist:    # first sighting == shortest distance
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


if __name__ == "__main__":
    g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert bfs_distances(g, "A") == {"A": 0, "B": 1, "C": 1, "D": 2}
    assert bfs_distances({"A": []}, "A") == {"A": 0}               # lone node
    # unreachable nodes simply don't appear
    assert bfs_distances({"A": ["B"], "B": [], "C": ["A"]}, "A") == {"A": 0, "B": 1}
    # chain: distance grows by one each hop
    assert bfs_distances({1: [2], 2: [3], 3: [4], 4: []}, 1) == {1: 0, 2: 1, 3: 2, 4: 3}
    # cycle terminates
    assert bfs_distances({"A": ["B"], "B": ["A"]}, "A") == {"A": 0, "B": 1}
    print("Breadth-First Search (BFS): all asserts passed")
