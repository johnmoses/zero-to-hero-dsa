# Dijkstra's Shortest Path

`TIER: 1` · **Pattern:** Greedy + Min-Heap (shortest path) · **Tags:** Graph, Heap
**See also:** [LeetCode 743 — Network Delay Time](https://leetcode.com/problems/network-delay-time/)

## Problem

Return shortest distances from `start` to every node (weighted adjacency list).

```
A->B(1),A->C(4),B->C(2),B->D(5),C->D(1) from A  ->  {A:0,B:1,C:3,D:4}
```

## When to use this pattern

Single-source shortest paths with **non-negative** weights. Signal words:
"shortest/cheapest path", weighted edges, no negatives. (Negatives → Bellman-Ford.)

## Key idea

A min-heap of `(dist, node)` always hands you the nearest unfinalized node; finalize
it, relax its edges, skip stale entries. O(E log V). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
