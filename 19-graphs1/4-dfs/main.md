# Depth-First Search (DFS)

`TIER: 1` · **Pattern:** DFS / Backtracking · **Tags:** Graph, Recursion
**See also:** [LeetCode 200 — Number of Islands](https://leetcode.com/problems/number-of-islands/)

## Problem

Return the order DFS visits nodes from `start` (neighbors taken in list order).

```
A->[B,C], B->[D], C->[D], D->[]  from "A"  ->  [A, B, D, C]
```

## When to use this pattern

Explore/flood a graph or grid, enumerate paths, detect cycles, count connected
components, topological order. Signal words: "visit everything reachable", "all
paths", "islands/regions".

## Key idea

Visit a node, recurse into each unvisited neighbor to full depth, backtrack. A
`visited` set makes cycles safe and bounds work to O(V+E). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
