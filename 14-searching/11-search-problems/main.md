# Binary Search on the Answer

`TIER: 1` · **Pattern:** Binary Search on the Answer · **Tags:** Array, Binary Search
**See also:** [LeetCode 875 — Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)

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
