# Union-Find (Disjoint Set Union)

`TIER: 1` · **Pattern:** Union-Find (DSU) · **Tags:** Union-Find, Graph
**See also:** [LeetCode 547 — Number of Provinces](https://leetcode.com/problems/number-of-provinces/)

## Problem

Maintain disjoint sets with two operations: `find(x)` (which set?) and `union(x, y)`
(merge). `connected(x, y)` answers whether two elements share a set.

```
union(0,1); union(1,2)  ->  connected(0,2) = True, connected(3,2) = False
```

## When to use this pattern

Connectivity, counting connected components, cycle detection in an **undirected**
graph, Kruskal's MST. Signal words: "are these connected?", "number of groups",
"merge accounts", "friend circles".

## Key idea

Each set is a tree whose root is its id. `find` walks to the root (compressing the
path on the way back); `union` links one root under the other by rank. Together these
give effectively O(1) amortized operations. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
