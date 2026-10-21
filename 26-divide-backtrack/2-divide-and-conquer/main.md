# Divide & Conquer (Merge Sort)

`TIER: 1` · **Pattern:** Divide & Conquer (canonical home) · **Tags:** Sorting, Recursion
**See also:** [LeetCode 912 — Sort an Array](https://leetcode.com/problems/sort-an-array/)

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
