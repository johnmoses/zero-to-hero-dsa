# Divide & Conquer (Merge Sort)

`TIER: 1` · **Pattern:** Divide & Conquer (canonical home) · **Tags:** Sorting, Recursion

## A real-world problem
An order system must sort **2,000 orders** by timestamp.
**Obvious approach:** selection sort: repeatedly find the smallest remaining order. That is **1,999,000 comparisons**, and it grows with the square of the number of orders.
**Why it breaks:** each pick re-examines orders that were already compared with each other in earlier picks.
**The tool:** split the list in half, sort each half recursively, then merge two sorted halves by comparing only their front elements. That is **19,383 comparisons**, about n log2 n.
**Same idea elsewhere:** sorting data too big for memory by merging sorted chunks, counting inversions, the closest pair of points, parallel sorting on many machines.
`python main.py` prints the measured numbers.
## Problem

Sort a list ascending.

```
[38,27,43,3,9,82,10] -> [3,9,10,27,38,43,82]
```

## When to use this pattern

A problem that splits into independent halves whose solutions merge cheaply. Signal
words: "sort", "count inversions", "closest pair", "merge two solved halves".

## Key idea

Sort each half recursively, then merge two sorted halves in linear time. log n levels
× O(n) merge = O(n log n), stable. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
