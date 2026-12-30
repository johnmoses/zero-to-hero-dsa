# Breadth-First Search (BFS)

`TIER: 1` · **Pattern:** BFS (shortest path, unweighted) · **Tags:** Graph, Queue

## The engine (real-world problem)
A network has **14 tiers with 2 redundant routers per tier**, and every router links to both
routers in the next tier. What is the **fewest hops from the entry to the exit**?
**Obvious approach:** list every path and keep the shortest. There are 2^14 = **16,384**
paths, and each extra tier doubles that number.
**Why it breaks:** the number of paths grows exponentially, but there are only **30 nodes**.
Most paths revisit the same nodes and recompute the same distances.
**The tool:** BFS explores in rings of increasing distance, so the first time it reaches a
node is by a shortest route. It touches each of the 30 nodes once.
**Same idea elsewhere:** "people you may know" is everyone exactly two hops away.
`python main.py` prints the measured numbers.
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
