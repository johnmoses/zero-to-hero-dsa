# Minimum Spanning Tree (Prim's)

`TIER: 1` · **Pattern:** Greedy + Min-Heap (MST) · **Tags:** Graph, Heap
**See also:** [LeetCode 1584 — Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/)

## Problem

Total weight of an MST of a connected, weighted, undirected graph.

```
5-node sample graph  ->  16
```

## When to use this pattern

Connect all nodes at minimum total cost: network/road/cable layout. Signal words:
"minimum cost to connect everything", weighted undirected graph, "spanning tree".

## Key idea

Grow a tree from any start; a min-heap holds crossing edges. Pop the lightest edge to
a new vertex, add it, push its edges. The lightest crossing edge is always safe (cut
property). O(E log V). See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
