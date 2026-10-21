# Bipartite Check (2-coloring)

`TIER: 1` · **Pattern:** BFS/DFS 2-coloring · **Tags:** Graph, BFS
**See also:** [LeetCode 785 — Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/)

## Problem

Return `True` iff the undirected graph can be 2-colored (no edge joins same-colored
nodes).

```
square 0-1-2-3-0  -> True        triangle 0-1-2-0  -> False
```

## When to use this pattern

"Split into two groups with all conflicts across groups." Signal words: team/side
assignment, conflict graphs, "possible bipartition", "no odd cycle".

## Key idea

BFS from each uncolored node, coloring neighbors the opposite color. A neighbor
already colored the same as the current node means an edge joins equal colors — not
bipartite. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
