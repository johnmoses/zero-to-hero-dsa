# Topological Sort

`TIER: 1` · **Pattern:** Topological Sort · **Tags:** Graph, DFS, DAG

## A real-world problem
A build system has **1,500 modules** and **2,997 dependencies** (module A must be built before module B). In what order can everything be built?
**Obvious approach:** repeatedly scan the module list for one whose dependencies are all built, build it, and scan again. That is **1,557,362 dependency checks**.
**Why it breaks:** each round re-checks modules that were not ready last round and are not ready now either.
**The tool:** a depth-first walk that records a module only after everything it points to is finished, then reverses the list, gives a valid order. That is **4,497 steps**: each module and each dependency once.
**Same idea elsewhere:** package installers, course prerequisite planning, spreadsheet recalculation, data-pipeline task ordering.
`python main.py` prints the measured numbers.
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
