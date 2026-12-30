"""
Topological Sort — rebuild-it-cold walkthrough.

SCENARIO:    A build system has 1,500 modules, each depending on a few others. In what order
             can they be built? Repeatedly scanning the module list for one whose dependencies
             are all built re-checks every unbuilt module on every round; a DFS-based
             topological sort orders them in one pass over modules and dependencies.
PATTERN:     order the nodes of a DAG so every edge u->v puts u BEFORE v. DFS finish
             order (reversed) gives exactly this; a node is emitted only after all
             the nodes it depends on.
WHEN TO USE: tasks with prerequisites, build/compile order, course scheduling, any
             "do A before B" dependency chain. Signal words: "prerequisite", "build
             order", "dependencies", "ordering on a DAG".

PROBLEM: given V nodes (0..V-1) and directed edges (u, v) meaning "u before v",
  return one valid ordering.
  V=6, edges 2->3,3->1,4->0,4->1,5->0,5->2  ->  e.g. [5,4,2,3,1,0]

KEY IDEA: DFS from each node; push a node onto a stack only AFTER recursing into all
  its successors. That guarantees every node appears before the ones it points to
  once you reverse the stack. O(V+E). (This assumes a DAG — a cycle has no valid order.)
"""


def topological_sort(V, edges):
    adj = [[] for _ in range(V)]
    for u, v in edges:
        adj[u].append(v)

    visited = [False] * V
    stack = []

    def dfs(node):
        visited[node] = True
        for nxt in adj[node]:
            if not visited[nxt]:
                dfs(nxt)
        stack.append(node)   # emitted only after all descendants are done

    for i in range(V):
        if not visited[i]:
            dfs(i)
    return stack[::-1]       # reverse finish order = topological order


def _is_valid_topo_order(order, V, edges):
    """Test helper: a permutation of 0..V-1 with every u before its v."""
    if sorted(order) != list(range(V)):
        return False
    pos = {node: i for i, node in enumerate(order)}
    return all(pos[u] < pos[v] for u, v in edges)


def scenario_demo():
    """Real-world scenario: a build order for 1,500 modules."""
    import random
    import sys
    rng = random.Random(15)
    V = 1500
    hidden = list(range(V))
    rng.shuffle(hidden)                                      # module ids are not in build order
    edges = []                                               # (a, b): a must be built before b
    for pos in range(1, V):
        for dep_pos in rng.sample(range(pos), min(2, pos)):
            edges.append((hidden[dep_pos], hidden[pos]))

    deps = {v: [] for v in range(V)}
    for a, b in edges:
        deps[b].append(a)
    built, order, naive_ops = set(), [], 0
    while len(order) < V:                                    # obvious approach: find one ready module, build it, rescan
        for module in range(V):
            if module in built:
                continue
            naive_ops += len(deps[module]) + 1
            if all(d in built for d in deps[module]):
                built.add(module)
                order.append(module)
                break                                        # restart the scan after every build
    assert _is_valid_topo_order(order, V, edges)

    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(10_000)
    try:
        topo = topological_sort(V, edges)
    finally:
        sys.setrecursionlimit(old_limit)
    assert _is_valid_topo_order(topo, V, edges)              # also a valid build order
    pattern_ops = V + len(edges)
    assert naive_ops > 10 * pattern_ops
    print(f"measured: rescanning checks = {naive_ops:,} | topological sort = {pattern_ops:,}")
    return {"V": V, "E": len(edges), "naive": naive_ops, "pattern": pattern_ops}


if __name__ == "__main__":
    edges = [(2, 3), (3, 1), (4, 0), (4, 1), (5, 0), (5, 2)]
    assert _is_valid_topo_order(topological_sort(6, edges), 6, edges)

    # simple chain 0->1->2->3 has exactly one valid order
    assert topological_sort(4, [(0, 1), (1, 2), (2, 3)]) == [0, 1, 2, 3]

    # no edges: any permutation valid; result is a permutation of all nodes
    assert sorted(topological_sort(3, [])) == [0, 1, 2]

    # diamond 0->1, 0->2, 1->3, 2->3
    d_edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    assert _is_valid_topo_order(topological_sort(4, d_edges), 4, d_edges)

    assert topological_sort(1, []) == [0]   # single node
    scenario_demo()
    print("Topological Sort: all asserts passed")
