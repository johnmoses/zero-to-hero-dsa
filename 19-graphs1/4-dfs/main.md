# Depth-First Search (DFS)

`TIER: 1` · **Pattern:** DFS / Backtracking · **Tags:** Graph, Recursion

## A real-world problem
A system has **2,000 services** in a dependency chain. Service 0 fails. Which services are affected, directly or through a chain of dependencies?
**Obvious approach:** keep re-scanning the whole dependency list, marking any service whose dependency is already marked, until a full pass changes nothing. That is **3,998,000 checks**, because a long chain needs about one pass per link.
**Why it breaks:** each pass discovers only one more link when the list happens to be in an unlucky order, and every pass rescans edges that were already used.
**The tool:** depth-first search follows a dependency as far as it goes, marks each service when first reached, and never revisits it. That is **3,999 visits**: each service and each dependency once.
**Same idea elsewhere:** finding everything reachable from a compromised host, detecting connected regions in an image, exploring every state of a puzzle, crawling a website.
`python main.py` prints the measured numbers.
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
