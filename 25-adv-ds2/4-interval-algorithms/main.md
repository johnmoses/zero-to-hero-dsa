# Interval Algorithms (Merge Intervals)

`TIER: 1` · **Pattern:** Sort-then-sweep intervals · **Tags:** Array, Sorting, Intervals
**See also:** [LeetCode 56 — Merge Intervals](https://leetcode.com/problems/merge-intervals/)

## Problem

Merge all overlapping intervals.

```
[(1,3),(2,6),(8,10),(15,18)] -> [(1,6),(8,10),(15,18)]
```

## When to use this pattern

Merge/insert/count overlapping ranges, free-time, meeting rooms. Signal words:
"intervals", "merge overlapping", "[start, end] ranges".

## Key idea

Sort by start; overlaps can only involve the most recent kept interval. If
`current.start <= last.end`, extend `last.end`; else start a new group. O(n log n).
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
