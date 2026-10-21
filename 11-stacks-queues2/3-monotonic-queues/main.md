# Monotonic Deque

`TIER: 1` · **Pattern:** Monotonic Deque · **Tags:** Deque, Sliding Window
**See also:** [LeetCode 239 — Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)

## Problem

Return the maximum of each contiguous window of size `k`.

```
Input:  nums = [1,3,-1,-3,5,3,6,7], k = 3  -> [3,3,5,5,6,7]
```

## When to use this pattern

Sliding-window maximum/minimum in O(n), where a per-window scan would be O(n·k).

## Key idea

A deque of indices with decreasing values keeps the window max at the front. A new
element evicts smaller values from the back; the front is dropped when it slides out
of range. Each index enters and leaves once → O(n). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
