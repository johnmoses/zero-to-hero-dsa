# Binary Search on the Answer

`TIER: 1` · **Pattern:** Binary Search on the Answer · **Tags:** Array, Binary Search

## A real-world problem
A job runner has **200 batches** to clear before a deadline. What is the **slowest speed** (jobs per hour) that still finishes in time? In our run it is **1,716**.
**Obvious approach:** try speeds 1, 2, 3 and so on until one meets the deadline. That is **1,716 full checks** of the backlog.
**Why it breaks:** the answer is a boundary, not a needle. Every speed below it fails and every speed above it works, so one check at the middle rules out half of all speeds.
**The tool:** binary search on the speed itself, not on an array. Check the middle speed. If it works, the answer is at or below it. If not, it is above it. That is **12 checks**.
**Same idea elsewhere:** the smallest server size that meets a latency target, the minimum capacity that ships all packages in D days, splitting work so the largest part is as small as possible.
`python main.py` prints the measured numbers.
## Problem

Piles of bananas; must finish within `h` hours. At speed `s`, pile `i` takes
`ceil(piles[i]/s)` hours. Return the smallest integer speed that finishes in time.

```
Input:  piles = [3,6,7,11], h = 8        -> 4
Input:  piles = [30,11,23,4,20], h = 5   -> 30
```

## When to use this pattern

"Minimize the maximum" / "maximize the minimum" / "smallest rate or capacity that
still works" — when you can't index an array but can write a feasibility check that
flips from false to true exactly once as the candidate grows.

## Key idea

`hours(s)` decreases as `s` grows, so "finishes within h" is monotonic. Binary-search
`s` in `[1 .. max(piles)]` for the first feasible speed. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
