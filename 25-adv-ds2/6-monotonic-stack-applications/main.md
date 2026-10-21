# Monotonic Stack Applications (Daily Temperatures)

`TIER: 1` · **Pattern:** Monotonic Stack (application) · **Tags:** Stack, Array
**See also:** [LeetCode 739 — Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)

> This applies the **Monotonic Stack** pattern to a distance-flavored problem. The
> full pattern walkthrough is the canonical home at
> [`../../11-stacks-queues2/2-monotonic-stacks`](../../11-stacks-queues2/2-monotonic-stacks).

## Problem

For each day, how many days until a warmer temperature? `0` if none.

```
Input:  [73,74,75,71,69,72,76,73]  -> [1,1,4,2,1,1,0,0]
```

## Key idea

Same mechanics as next-greater-element, but store the index gap (a distance) instead
of the value. The stack holds days awaiting a warmer one; a warmer day resolves them
with the difference in indices. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
