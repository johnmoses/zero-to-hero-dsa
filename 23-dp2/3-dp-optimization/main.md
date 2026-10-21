# DP Optimization (rolling variables)

`TIER: 1` · **Pattern:** Space-optimized DP · **Tags:** DP
**See also:** [LeetCode 509 — Fibonacci Number](https://leetcode.com/problems/fibonacci-number/)

## Problem

Compute the nth Fibonacci number in O(1) space.

```
fib(0)=0, fib(1)=1, fib(10)=55
```

## When to use this pattern

Any 1D DP whose recurrence reaches back a constant number of steps (Fibonacci,
climbing stairs, house robber, max subarray). Signal words: "O(n) DP but O(1)
space", "optimize the DP's memory".

## Key idea

`dp[i] = dp[i-1] + dp[i-2]` only reads the last two entries, so the full array wastes
memory. Keep two rolling variables and slide them forward → O(1) space, same O(n)
time. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
