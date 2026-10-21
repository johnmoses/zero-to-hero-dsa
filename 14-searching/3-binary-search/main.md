# Binary Search on Index

`TIER: 1` · **Pattern:** Binary Search on Index · **Tags:** Array, Binary Search
**See also:** [LeetCode 704 — Binary Search](https://leetcode.com/problems/binary-search/)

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
