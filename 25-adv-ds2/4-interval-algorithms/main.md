# Interval Algorithms (Merge Intervals)

`TIER: 1` · **Pattern:** Sort-then-sweep intervals · **Tags:** Array, Sorting, Intervals

## A real-world problem
A calendar service has **1,500 meetings** from several people. Merge them into the **596** blocks of time when anyone is busy.
**Obvious approach:** look for any two overlapping meetings, join them, and repeat until no pair overlaps. That is **969,470 pair checks**.
**Why it breaks:** after every join the search starts over and compares pairs that were already known not to overlap.
**The tool:** sort the meetings by start time. Now any overlap is with the block just before, so one pass either extends that block or starts a new one. That is about **18,000 steps**, dominated by the sort.
**Same idea elsewhere:** merging IP ranges in firewall rules, combining booked time slots, finding free time, coalescing memory ranges.
`python main.py` prints the measured numbers.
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
