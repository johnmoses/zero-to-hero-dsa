# Bellman-Ford Shortest Path

`TIER: 1` · **Pattern:** Edge Relaxation (shortest path) · **Tags:** Graph

## A real-world problem
A currency desk quotes rates between **12 currencies**. Is there any loop of trades that ends with more money than it started with?
**Obvious approach:** try every loop of up to 7 trades from one currency. To prove there is no arbitrage that is **709,192 steps**, and a loop with 8 or more trades would still be missed.
**Why it breaks:** the number of possible loops multiplies with every extra currency and every extra trade, and the check can never be sure.
**The tool:** store each rate as the weight `-log(rate)`. A profitable loop is exactly a negative cycle. Bellman-Ford relaxes every edge up to V times, then one more pass. If anything still improves, there is a negative cycle. That is **1,584 edge checks**, for loops of any length.
**Same idea elsewhere:** spotting arbitrage in exchange markets, shortest paths when some edges give credit back, constraint systems like 'A starts at least 3 minutes after B'.
`python main.py` prints the measured numbers.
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
