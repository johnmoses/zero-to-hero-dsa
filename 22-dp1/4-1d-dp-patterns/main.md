# 1D DP Patterns

`TIER: 1` · **Pattern:** 1D Dynamic Programming · **Tags:** DP
**See also:** [LeetCode 70 — Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)

## Problem

Climbing `n` stairs taking 1 or 2 steps at a time — how many distinct ways?

```
n = 2 -> 2    n = 5 -> 8
```

## When to use this pattern

Count ways / min cost along a 1-D sequence where each state depends on a few
previous states. Signal words: "how many ways", "each step you can do X or Y",
"min/max cost to reach n".

## Key idea

You reach step `i` from `i-1` or `i-2`, so `dp[i] = dp[i-1] + dp[i-2]` (Fibonacci).
Each state reuses two solved subproblems → O(n). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
