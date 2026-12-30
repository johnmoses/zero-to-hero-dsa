"""
Strongly Connected Components (Kosaraju's) — rebuild-it-cold walkthrough.

SCENARIO:    A package manager has 600 packages, and some depend on each other in circles. Which
             packages are tied together in circular groups that must be released together?
             Running a search from every package and comparing everyone's reach repeats a full
             traversal per package; Kosaraju's algorithm needs two traversals in total.
PATTERN:     two-pass DFS. An SCC is a maximal set of nodes each reachable from every
             other. Kosaraju finds them with a DFS finish-order, then a DFS on the
             reversed graph.
WHEN TO USE: find mutually-reachable groups in a directed graph, condense a graph into
             a DAG of components, detect 2-way reachability. Signal: "strongly
             connected", "mutually reachable", "cycles grouped".

PROBLEM: return the SCCs of a directed graph as a list of node-lists.
  0->1->2->0, 2->3->4  ->  {0,1,2}, {3}, {4}

KEY IDEA: pass 1 — DFS the graph, pushing each node when it FINISHES (so sinks go
  deep in the stack). pass 2 — pop nodes in reverse finish order and DFS the REVERSED
  graph; each DFS tree is exactly one SCC. Reversing flips reachability so a traversal
  can't leak out of its component. O(V+E).
"""

from collections import defaultdict


def kosaraju_scc(graph):
    def dfs(g, v, seen, out):
        seen.add(v)
        for nbr in g[v]:
            if nbr not in seen:
                dfs(g, nbr, seen, out)
        out.append(v)

    # pass 1: finish order
    seen, order = set(), []
    for v in graph:
        if v not in seen:
            dfs(graph, v, seen, order)

    # reversed graph
    rev = defaultdict(list)
    for u in graph:
        for v in graph[u]:
            rev[v].append(u)

    # pass 2: DFS reversed graph in reverse finish order
    seen.clear()
    sccs = []
    for v in reversed(order):
        if v not in seen:
            comp = []
            dfs(rev, v, seen, comp)
            sccs.append(comp)
    return sccs


def _normalize(sccs):
    """Canonical form for comparison: each component sorted, list sorted."""
    return sorted(sorted(c) for c in sccs)


def scenario_demo():
    """Real-world scenario: find groups of packages that depend on each other in circles."""
    import random
    import sys
    rng = random.Random(19)
    groups, size = 60, 10
    V = groups * size
    ids = list(range(V))
    rng.shuffle(ids)
    members = [ids[g * size:(g + 1) * size] for g in range(groups)]
    graph = {v: [] for v in range(V)}
    for g, ring in enumerate(members):                       # each group depends on itself in a ring
        for a, b in zip(ring, ring[1:] + ring[:1]):
            graph[a].append(b)
        graph[ring[0]].append(ring[size // 2])               # a chord inside the group
        if g:
            graph[rng.choice(ring)].append(rng.choice(members[rng.randrange(g)]))   # dependency on an earlier group
    E = sum(len(v) for v in graph.values())

    reach, naive_ops = {}, 0
    for start in graph:                                      # obvious approach: a full search from every package
        seen, stack = {start}, [start]
        while stack:
            u = stack.pop()
            naive_ops += 1 + len(graph[u])
            for v in graph[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        reach[start] = seen
    naive_groups = sorted(sorted(u for u in reach[v] if v in reach[u]) for v in graph)
    naive_groups = sorted({tuple(g) for g in naive_groups})
    naive_groups = [list(g) for g in naive_groups]

    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(10_000)
    try:
        found = _normalize(kosaraju_scc(graph))
    finally:
        sys.setrecursionlimit(old_limit)
    assert found == naive_groups and len(found) == groups    # same answer: 60 groups
    pattern_ops = 2 * (V + E)
    assert naive_ops > 20 * pattern_ops
    print(f"measured: search-from-every-package steps = {naive_ops:,} | Kosaraju = {pattern_ops:,}")
    return {"V": V, "E": E, "groups": groups, "naive": naive_ops, "pattern": pattern_ops}


if __name__ == "__main__":
    graph = {0: [1], 1: [2], 2: [0, 3], 3: [4], 4: []}
    assert _normalize(kosaraju_scc(graph)) == [[0, 1, 2], [3], [4]]

    # no edges: every node is its own SCC
    assert _normalize(kosaraju_scc({0: [], 1: [], 2: []})) == [[0], [1], [2]]
    # one big cycle: a single SCC
    assert _normalize(kosaraju_scc({0: [1], 1: [2], 2: [0]})) == [[0, 1, 2]]
    # two separate 2-cycles
    assert _normalize(kosaraju_scc({0: [1], 1: [0], 2: [3], 3: [2]})) == [[0, 1], [2, 3]]
    scenario_demo()
    print("Strongly Connected Components (Kosaraju's): all asserts passed")
