# Strongly Connected Components (Kosaraju's)

`TIER: 1` · **Pattern:** Two-pass DFS (SCC) · **Tags:** Graph, DFS
**See also:** [Tarjan/Kosaraju SCC — Wikipedia](https://en.wikipedia.org/wiki/Strongly_connected_component)

## A real-world problem
A package manager has **600 packages** and **719 dependencies**. Some packages depend on each other in circles. Which circular groups exist? Here there are **60**.
**Obvious approach:** run a search from every package, then call two packages 'together' if each can reach the other. That is **73,760 steps**.
**Why it breaks:** every search re-explores almost the same part of the graph as the one before it.
**The tool:** Kosaraju's algorithm runs one depth-first search to record finishing order, then a second search on the reversed graph in reverse finishing order. Each tree of the second search is exactly one group. That is **2,638 steps**.
**Same idea elsewhere:** grouping mutually recursive functions in a compiler, finding clusters of web pages that link to each other, condensing a graph into a dependency DAG.
`python main.py` prints the measured numbers.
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
