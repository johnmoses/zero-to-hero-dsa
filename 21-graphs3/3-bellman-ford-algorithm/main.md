# Bellman-Ford Shortest Path

`TIER: 1` · **Pattern:** Edge Relaxation (shortest path) · **Tags:** Graph
**See also:** [LeetCode 787 — Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/)

## Problem

Distances from `src`; report a negative-weight cycle if one is reachable.

```
V=5 with negative edges  ->  [0, -1, 2, -2, 1]   (or None if a neg cycle exists)
```

## When to use this pattern

Single-source shortest paths with possible **negative** weights, or when you must
detect a negative cycle. Signal words: "negative edges", "detect negative cycle",
"at most k edges". O(V·E), slower than Dijkstra.

## Key idea

A shortest path uses ≤ V−1 edges, so relaxing every edge V−1 times propagates all
best distances. A further improving pass proves a negative cycle. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
