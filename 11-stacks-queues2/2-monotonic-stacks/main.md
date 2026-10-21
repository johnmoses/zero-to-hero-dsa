# Monotonic Stack

`TIER: 1` · **Pattern:** Monotonic Stack (canonical home) · **Tags:** Stack, Array
**See also:** [LeetCode 496 — Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)

## Problem

For each index, find the first value to its right that is strictly greater, or `-1`.

```
Input:  [2, 1, 2, 4, 3]  -> [4, 2, 4, -1, -1]
```

## When to use this pattern

"Next/previous greater or smaller element", stock spans, daily temperatures,
largest rectangle in a histogram — when each item needs the nearest item on one
side that beats it.

## Key idea

Keep a stack of indices still waiting for a greater element, kept decreasing by
value. A new value resolves every smaller waiting index (pop and fill), then waits
its own turn. Each index is pushed/popped once → O(n). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
