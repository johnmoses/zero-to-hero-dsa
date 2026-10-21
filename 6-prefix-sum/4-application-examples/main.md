# Prefix Sum Applications (Subarray Sum Equals K)

`TIER: 1` · **Pattern:** Prefix Sum + Hash Map · **Tags:** Array, Prefix Sum, Hash Table
**See also:** [LeetCode 560 — Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)

## Problem

Count contiguous subarrays of `nums` whose sum equals `k`.

```
nums=[1,1,1], k=2 -> 2        nums=[1,2,3], k=3 -> 2
```

## When to use this pattern

Count/find subarrays with an exact sum when values may be **negative** (so sliding
window won't work). Signal words: "number of subarrays summing to k", "contiguous
sum equals", "count ranges with sum = target".

## Key idea

A subarray ending here sums to `k` when some earlier prefix equalled `running - k`.
Keep a map of prefix-sum counts, add `seen[running - k]` each step, seed `seen[0]=1`.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
