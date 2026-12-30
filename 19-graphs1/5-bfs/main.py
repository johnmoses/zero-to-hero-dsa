"""
Breadth-First Search (BFS) — rebuild-it-cold walkthrough.

SCENARIO:    A network has 14 tiers with 2 redundant routers per tier, fully linked between
             tiers. Find the fewest hops from the entry to the exit. Trying every path means
             looking at 2^14 = 16,384 of them; BFS touches each of the 30 nodes once.
             The same traversal answers "people you may know" (everyone at distance 2).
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


def friends_of_friends(graph, user):
    """Variation: 'people you may know' = nodes exactly two hops away."""
    dist = bfs_distances(graph, user)
    return sorted(node for node, d in dist.items() if d == 2)


def scenario_demo():
    """Real-world scenario: fewest hops through a redundant multi-tier network."""
    tiers = 14
    graph = {"entry": [(0, 0), (0, 1)], "exit": []}
    for t in range(tiers):
        nxt = [(t + 1, 0), (t + 1, 1)] if t + 1 < tiers else ["exit"]
        graph[(t, 0)] = list(nxt)
        graph[(t, 1)] = list(nxt)

    def shortest_by_trying_every_path(start, goal):
        # Obvious approach: enumerate every simple path and keep the shortest.
        stats = {"paths": 0, "best": float("inf")}

        def walk(node, length, seen):
            if node == goal:
                stats["paths"] += 1
                stats["best"] = min(stats["best"], length)
                return
            for nb in graph[node]:
                if nb not in seen:
                    walk(nb, length + 1, seen | {nb})

        walk(start, 0, {start})
        return stats["best"], stats["paths"]

    best, paths = shortest_by_trying_every_path("entry", "exit")
    dist = bfs_distances(graph, "entry")
    assert dist["exit"] == best == tiers + 1                   # same answer
    assert paths == 2 ** tiers and len(dist) == 2 * tiers + 2  # 16,384 paths vs 30 nodes
    print(f"measured: paths examined = {paths:,} | BFS nodes visited = {len(dist)}")

    # Variation: friends of friends.
    social = {"ana": ["bo", "cy"], "bo": ["ana", "di"], "cy": ["ana", "di", "ed"],
              "di": ["bo", "cy"], "ed": ["cy", "fay"], "fay": ["ed"]}
    assert friends_of_friends(social, "ana") == ["di", "ed"]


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
    scenario_demo()
    print("Breadth-First Search (BFS): all asserts passed")
