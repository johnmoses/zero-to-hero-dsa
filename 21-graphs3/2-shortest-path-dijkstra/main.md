# Dijkstra's Shortest Path

`TIER: 1` · **Pattern:** Greedy + Min-Heap (shortest path) · **Tags:** Graph, Heap

## A real-world problem
A delivery app has a city grid of **2,500 intersections** and **9,800 one-way road segments**, each with its own travel time. What is the fastest time from the depot to every intersection?
**Obvious approach:** re-check every road, improving any arrival time that can be shortened, until a full pass changes nothing. That took **51 passes** and **499,800 checks** here.
**Why it breaks:** most roads are re-checked many times after their start intersection is already settled, so the effort is spent on work that cannot change anything.
**The tool:** Dijkstra keeps the unsettled intersections in a min-heap. The nearest one is final the moment it leaves the heap, so each intersection is settled once. That is **6,227 heap operations**. It needs non-negative travel times.
**Same idea elsewhere:** map routing, network packet routing, game pathfinding, cheapest-flight search.
`python main.py` prints the measured numbers.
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
