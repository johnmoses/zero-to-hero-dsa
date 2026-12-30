"""
Bipartite Check (2-coloring) — rebuild-it-cold walkthrough.

SCENARIO:    Sixteen players are split into two teams, and some pairs must not be on the same
             team. Trying every split is 2^15 attempts to prove that no valid split exists,
             and the count doubles with every extra player. A two-coloring walk decides it in
             one pass over players and conflicts.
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


def scenario_demo():
    """Real-world scenario: split players into two teams with no conflicting pair together."""
    n = 16
    ring = {i: [(i - 1) % n, (i + 1) % n] for i in range(n)}               # conflicts around a circle
    odd = {i: list(v) for i, v in ring.items()}
    odd[0].append(2)
    odd[2].append(0)                                                       # one extra conflict makes a triangle 0-1-2

    def try_every_split(graph):
        conflicts = [(u, v) for u in graph for v in graph[u] if u < v]
        tries = 0
        for mask in range(1 << (n - 1)):                     # player 0 is fixed on team 0
            tries += 1
            team = [0] + [(mask >> i) & 1 for i in range(n - 1)]
            if all(team[u] != team[v] for u, v in conflicts):
                return True, tries
        return False, tries

    ok_ring, tries_ring = try_every_split(ring)
    ok_odd, tries_odd = try_every_split(odd)
    assert ok_ring is True and is_bipartite(ring) is True                 # a split exists
    assert ok_odd is False and is_bipartite(odd) is False                 # none exists: all splits tried
    pattern_ops = n + sum(len(v) for v in odd.values())                   # each player and each conflict once
    assert tries_odd > 100 * pattern_ops
    print(f"measured: splits tried to prove 'impossible' = {tries_odd:,} | 2-coloring = {pattern_ops} steps")
    return {"n": n, "naive": tries_odd, "pattern": pattern_ops}


if __name__ == "__main__":
    square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    assert is_bipartite(square) is True            # even cycle
    triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    assert is_bipartite(triangle) is False         # odd cycle
    assert is_bipartite({0: [], 1: [], 2: []}) is True   # no edges
    assert is_bipartite({0: [1], 1: [0]}) is True        # single edge
    # two components, one of them an odd cycle -> whole graph fails
    assert is_bipartite({0: [1], 1: [0], 2: [3, 4], 3: [2, 4], 4: [2, 3]}) is False
    scenario_demo()
    print("Bipartite Check (2-coloring): all asserts passed")
