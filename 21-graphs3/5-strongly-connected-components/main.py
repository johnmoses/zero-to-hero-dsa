"""
Strongly Connected Components (Kosaraju's) — rebuild-it-cold walkthrough.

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


if __name__ == "__main__":
    graph = {0: [1], 1: [2], 2: [0, 3], 3: [4], 4: []}
    assert _normalize(kosaraju_scc(graph)) == [[0, 1, 2], [3], [4]]

    # no edges: every node is its own SCC
    assert _normalize(kosaraju_scc({0: [], 1: [], 2: []})) == [[0], [1], [2]]
    # one big cycle: a single SCC
    assert _normalize(kosaraju_scc({0: [1], 1: [2], 2: [0]})) == [[0, 1, 2]]
    # two separate 2-cycles
    assert _normalize(kosaraju_scc({0: [1], 1: [0], 2: [3], 3: [2]})) == [[0, 1], [2, 3]]
    print("Strongly Connected Components (Kosaraju's): all asserts passed")
