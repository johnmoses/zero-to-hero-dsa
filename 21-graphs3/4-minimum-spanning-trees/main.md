# Minimum Spanning Tree (Prim's)

`TIER: 1` · **Pattern:** Greedy + Min-Heap (MST) · **Tags:** Graph, Heap

## A real-world problem
A company has **300 offices** scattered over a region and must connect them all to one network. Cable cost is proportional to distance.
**Obvious approach:** run a cable from the head office to every other office. In our run that costs **175,032** units of cable.
**Why it breaks:** distant offices each get their own long cable, even when they sit next to a closer office that is already connected.
**The tool:** Prim's algorithm grows a tree: repeatedly add the cheapest cable that reaches a new office. That connects the same 300 offices for **11,462** units, **15.3x cheaper**.
**Same idea elsewhere:** laying fiber or roads, wiring a circuit board, clustering data points, designing a low-cost network of pipes.
`python main.py` prints the measured numbers.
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
