# Binary Search on Index

`TIER: 1` · **Pattern:** Binary Search on Index · **Tags:** Array, Binary Search

## The engine (real-world problem)
An orders table holds **1,000,000 sorted order ids**. A support tool must check whether one
id exists.
**Obvious approach:** scan from the start. For an id that is not there, that reads all
**1,000,000** entries.
**Why it breaks:** the data is sorted, and a scan ignores that. Every comparison could rule
out half of what is left, but the scan rules out one entry.
**The tool:** binary search reads the middle, discards the half that cannot contain the id,
and repeats. For 1,000,000 entries that is about 20 steps, or **40 reads** (two per step).
**Same idea elsewhere:** `git bisect` finds the first bad commit this way. 1,000 commits need
at most **10 test runs**, not up to 1,000. `python main.py` prints the measured numbers.
## Problem

Return the index of `target` in sorted `nums`, or `-1` if absent.

```
Input:  nums = [1,2,3,4,5,6,7], target = 4  -> 3
Input:  nums = [1,2,3],         target = 9  -> -1
```

## When to use this pattern

Sorted array; find an element, a boundary, or the first index where a condition
flips. Signal words: "sorted", "find/search", "O(log n)".

## Key idea

Track `[low, high]`. Compare `mid` to target; discard the half that can't contain
it. O(log n). Canonical home for the Binary Search pattern — see
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
