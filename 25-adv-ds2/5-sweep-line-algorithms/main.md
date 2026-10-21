# Sweep Line (Max Overlapping Intervals)

`TIER: 1` · **Pattern:** Sweep Line · **Tags:** Array, Sorting, Intervals
**See also:** [LeetCode 253 — Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/)

## Problem

Maximum number of intervals overlapping at any single point.

```
[(1,4),(2,5),(3,6)] -> 3
```

## When to use this pattern

"Max number of overlaps", min meeting rooms, skyline, point-in-ranges. Signal: many
intervals, you care how many are active at once.

## Key idea

Each interval becomes a `+1` start and `-1` end event; sort by position (ends before
starts at ties) and sweep a running count, tracking its peak. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
