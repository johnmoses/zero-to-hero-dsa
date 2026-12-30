# DP Optimization (rolling variables)

`TIER: 1` · **Pattern:** Space-optimized DP · **Tags:** DP

## A real-world problem
Two files of **2,000 lines** each are compared with the longest-common-subsequence table. They share **489** lines in order.
**Obvious approach:** store the whole table. That is **4,004,001 numbers** in memory, and it grows with rows times columns: two 20,000-line files would need about 400 million.
**Why it breaks:** each row of the table is computed only from the row above it. Older rows are never read again, yet they stay in memory.
**The tool:** keep just the previous row and the current one. That is **4,002 numbers**, growing with one file's length only. The same trick turns Fibonacci from n stored values into two.
**Same idea elsewhere:** large sequence alignments, any DP whose rows depend only on the previous row, knapsack with a rolling array.
`python main.py` prints the measured numbers.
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
