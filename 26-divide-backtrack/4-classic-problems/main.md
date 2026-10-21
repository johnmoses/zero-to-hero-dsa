# Classic D&C (Quickselect — kth smallest)

`TIER: 1` · **Pattern:** Divide & Conquer (prune one side) · **Tags:** Array, Recursion, Quickselect
**See also:** [LeetCode 215 — Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)

## Problem

Return the kth **smallest** element (k is 1-based).

```
[7,10,4,3,20,15], k=3 -> 7        k=1 -> 3
```

## When to use this pattern

Find the kth smallest/largest or the median without fully sorting. Signal words:
"kth largest/smallest", "median", "top k" when one value is wanted. Average O(n).

## Key idea

Partition around a pivot (pivot lands at its final index `p`); recurse into only the
half that contains index `k-1`. Discarding one half each step gives O(n) average.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
