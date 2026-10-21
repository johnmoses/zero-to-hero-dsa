# Breadth-First Search (BFS)

`TIER: 1` · **Pattern:** BFS (shortest path, unweighted) · **Tags:** Graph, Queue
**See also:** [LeetCode 1091 — Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/)

## Problem

Return the shortest-path distance (in edges) from `start` to every reachable node.

```
A->[B,C], B->[D], C->[D], D->[]  from "A"  ->  {A:0, B:1, C:1, D:2}
```

## When to use this pattern

"Fewest steps/moves", shortest path with equal-weight edges, level-order traversal,
nearest-X. Signal words: "minimum number of steps", "shortest", "level by level".

## Key idea

A FIFO queue explores nodes in rings of increasing distance, so the first time BFS
reaches a node is via a shortest path — record it once. O(V+E). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
