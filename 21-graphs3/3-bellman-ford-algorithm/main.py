"""
Bellman-Ford Shortest Path — rebuild-it-cold walkthrough.

SCENARIO:    A currency desk wants to know whether any loop of trades (USD -> EUR -> JPY -> USD)
             ends with more money than it started with. That is an arbitrage. Turning each rate
             into a weight -log(rate) makes an arbitrage a negative cycle, and trying every loop
             explodes with the number of currencies, while Bellman-Ford checks all loops at once.
PATTERN:     edge relaxation repeated V-1 times. Unlike Dijkstra it tolerates NEGATIVE
             edges and can detect negative cycles.
WHEN TO USE: single-source shortest paths when weights may be negative, or you must
             report a negative cycle. Signal: "negative edges", "detect negative cycle",
             "at most k edges". Slower than Dijkstra: O(V*E).

PROBLEM: distances from `src`; return None if a negative-weight cycle is reachable.
  V=5 with a path 0->1(-1)->... settles to [0,-1,2,-2,1].

KEY IDEA: a shortest path uses at most V-1 edges, so relaxing EVERY edge V-1 times is
  enough to propagate the best distances. One extra relaxation pass that still improves
  something proves a negative cycle exists (distances would otherwise be stable).
"""


def bellman_ford(V, edges, src):
    dist = [float("inf")] * V
    dist[src] = 0
    for _ in range(V - 1):                 # V-1 full relaxation passes
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    for u, v, w in edges:                  # one more pass: any improvement = neg cycle
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None
    return dist


def scenario_demo():
    """Real-world scenario: detect currency arbitrage among 12 currencies."""
    import math
    import random
    rng = random.Random(17)
    k, fee = 12, 0.005
    price = [rng.uniform(0.5, 100) for _ in range(k)]
    rates = {(i, j): price[i] / price[j] * (1 - fee) for i in range(k) for j in range(k) if i != j}

    def to_edges(r):
        return [(i, j, -math.log(r[(i, j)])) for (i, j) in r]    # profit loop = negative cycle

    # Obvious approach: try every trading loop of up to 7 trades that starts and ends in currency 0.
    def try_every_loop(r, max_trades=7):
        extensions, found = 0, False
        stack = [(0, 1 << 0, 1, 1.0)]                        # (currency, visited, trades so far, value)
        while stack:
            node, seen, trades, value = stack.pop()
            for nxt in range(k):
                if nxt == node:
                    continue
                extensions += 1
                new_value = value * r[(node, nxt)]
                if nxt == 0:
                    if trades >= 2 and new_value > 1 + 1e-9:
                        found = True
                elif not (seen >> nxt) & 1 and trades + 1 < max_trades:
                    stack.append((nxt, seen | (1 << nxt), trades + 1, new_value))
        return found, extensions

    clean_found, naive_extensions = try_every_loop(rates)
    edges = to_edges(rates)
    assert clean_found is False and bellman_ford(k, edges, 0) is not None   # no arbitrage, proven

    planted = dict(rates)
    planted[(1, 2)] *= 1.05                                  # one mispriced pair creates a profitable loop
    assert try_every_loop(planted)[0] is True
    assert bellman_ford(k, to_edges(planted), 0) is None     # Bellman-Ford reports the negative cycle
    pattern_ops = k * len(edges)                             # V passes over all edges
    assert naive_extensions > 100 * pattern_ops
    print(f"measured: loops checked = {naive_extensions:,} (and loops longer than 7 are missed) | Bellman-Ford = {pattern_ops:,} edge checks")
    return {"k": k, "naive": naive_extensions, "pattern": pattern_ops}


if __name__ == "__main__":
    edges = [(0, 1, -1), (0, 2, 4), (1, 2, 3), (1, 3, 2),
             (1, 4, 2), (3, 2, 5), (3, 1, 1), (4, 3, -3)]
    assert bellman_ford(5, edges, 0) == [0, -1, 2, -2, 1]

    assert bellman_ford(3, [(0, 1, 5), (1, 2, 3)], 0) == [0, 5, 8]   # simple chain
    assert bellman_ford(2, [], 0) == [0, float("inf")]               # unreachable node

    # negative cycle 0->1(1), 1->0(-2): total -1 per loop
    assert bellman_ford(2, [(0, 1, 1), (1, 0, -2)], 0) is None
    scenario_demo()
    print("Bellman-Ford Shortest Path: all asserts passed")
