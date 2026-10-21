# Topological Sort

`TIER: 1` · **Pattern:** Topological Sort · **Tags:** Graph, DFS, DAG
**See also:** [LeetCode 210 — Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)

## Problem

Given `V` nodes and directed edges `(u, v)` meaning "u before v", return one valid
ordering.

```
V=6, edges 2->3,3->1,4->0,4->1,5->0,5->2  ->  e.g. [5,4,2,3,1,0]
```

## When to use this pattern

Tasks with prerequisites, build/compile order, course scheduling, any "do A before
B" dependency. Signal words: "prerequisite", "build order", "dependencies",
"ordering on a DAG".

## Key idea

DFS each node; push it only after recursing into all its successors. Reversing that
finish order puts every node before the ones it points to. O(V+E); assumes a DAG.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
