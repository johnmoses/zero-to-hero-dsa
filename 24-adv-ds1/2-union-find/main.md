# Union-Find (Disjoint Set Union)

`TIER: 1` · **Pattern:** Union-Find (DSU) · **Tags:** Union-Find, Graph

## A real-world problem
A customer database has **2,000 records** and **1,500 'same person' matches**. How many distinct customers are there? Here: **581**. And are two given records the same person?
**Obvious approach:** give every record a group label, and on each match relabel all records of one group. That is **2,838,000 steps**, because each merge scans the whole table.
**Why it breaks:** relabeling touches every record even though a merge only needs to say 'these two groups are now one'.
**The tool:** union-find stores each record's parent. A merge links one group's root under the other's, and path compression flattens long chains on the way. That is **21,100 parent reads** for all merges, the finds, and the final count.
**Same idea elsewhere:** network connectivity, Kruskal's minimum spanning tree, grouping pixels into regions, detecting cycles in undirected graphs.
`python main.py` prints the measured numbers.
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
