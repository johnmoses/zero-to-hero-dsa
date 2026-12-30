# 1D DP Patterns

`TIER: 1` · **Pattern:** 1D Dynamic Programming · **Tags:** DP

## A real-world problem
A flooring company must count the ways to tile a 2 x **30** strip with 1 x 2 tiles. The answer is **1,346,269** ways.
**Obvious approach:** recurse: the ways for a strip of length k is the ways for k-1 plus the ways for k-2. That makes **1,664,079 calls**, and the count roughly doubles with every extra column.
**Why it breaks:** the same smaller strips are solved over and over. The strip of length 10 alone is solved thousands of times.
**The tool:** solve each length once, from the smallest up, and write the answer in a table. Each new entry is the sum of the two before it. That is **30 steps**.
**Same idea elsewhere:** counting ways to make change in order, counting paths through a grid, any count where the answer for size n builds on smaller sizes.
`python main.py` prints the measured numbers.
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
