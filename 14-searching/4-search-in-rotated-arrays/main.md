# Search in Rotated Sorted Array

`TIER: 1` · **Pattern:** Binary Search (variant) · **Tags:** Array, Binary Search

## A real-world problem
A ring buffer holds **1,000,000 sorted timestamps**, but it has wrapped around, so the smallest value sits at an unknown position. Does a given timestamp exist?
**Obvious approach:** scan the buffer. For a value that is not there, that is **1,000,000 reads**.
**Why it breaks:** the data is almost sorted: it is two sorted runs joined at the wrap point. A scan ignores that structure.
**The tool:** binary search still works. At every step at least one half is sorted. Check whether the target lies inside the sorted half, and keep that half or the other. That is **100 reads** for 1,000,000 entries.
**Same idea elsewhere:** rotated sorted arrays in interviews, circular log files, finding the minimum of a rotated array.
`python main.py` prints the measured numbers.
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
