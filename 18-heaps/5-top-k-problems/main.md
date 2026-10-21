# Top-K Elements

`TIER: 1` · **Pattern:** Heap / Top-K · **Tags:** Heap, Priority Queue
**See also:** [LeetCode 215 — Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)

## Problem

Return the `k` largest values of `nums`, sorted ascending.

```
Input:  nums = [3,1,4,1,5,9,2,6,5], k = 3  -> [5, 6, 9]
```

## When to use this pattern

k largest/smallest, k most frequent, k closest points, running median, merge k
sorted lists. Signal words: "top k", "k largest/smallest", "k closest".

## Key idea

Keep a size-k **min**-heap of the best candidates. Its root is the weakest kept
value, so a newcomer only matters if it beats the root — then pop the root and push
it. O(n log k), better than a full O(n log n) sort when k ≪ n. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
