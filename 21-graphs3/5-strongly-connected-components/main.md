# Strongly Connected Components (Kosaraju's)

`TIER: 1` · **Pattern:** Two-pass DFS (SCC) · **Tags:** Graph, DFS
**See also:** [Tarjan/Kosaraju SCC — Wikipedia](https://en.wikipedia.org/wiki/Strongly_connected_component)

## Problem

Return the strongly connected components (maximal mutually-reachable groups) of a
directed graph.

```
0->1->2->0, 2->3->4  ->  {0,1,2}, {3}, {4}
```

## When to use this pattern

Find mutually-reachable groups, condense a digraph into a DAG of components, detect
2-way reachability. Signal words: "strongly connected", "mutually reachable".

## Key idea

Pass 1: DFS pushing each node on finish. Pass 2: pop in reverse finish order and DFS
the **reversed** graph — each DFS tree is one SCC. O(V+E). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
