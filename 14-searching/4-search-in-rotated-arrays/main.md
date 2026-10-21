# Search in Rotated Sorted Array

`TIER: 1` · **Pattern:** Binary Search (variant) · **Tags:** Array, Binary Search
**See also:** [LeetCode 33 — Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)

## Problem

A sorted array of distinct values rotated at an unknown pivot. Return the index of
`target`, or `-1`.

```
Input:  nums = [4,5,6,7,0,1,2], target = 0  -> 4
Input:  nums = [4,5,6,7,0,1,2], target = 3  -> -1
```

## When to use this pattern

A sorted array rotated at an unknown pivot, still wanting O(log n). Signal words:
"rotated sorted array", "find target in O(log n)".

## Key idea

At each step, `mid` splits the array so that at least one half is still sorted.
Detect the sorted half (`nums[low] <= nums[mid]`), check whether target falls in its
value range, and keep that half if so. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
