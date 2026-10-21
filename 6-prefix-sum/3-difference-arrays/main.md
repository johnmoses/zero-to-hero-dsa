# Difference Arrays

`TIER: 1` · **Pattern:** Prefix Sum / Difference Array · **Tags:** Array, Prefix Sum
**See also:** [LeetCode 1109 — Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/)

## Problem

Apply range-add updates to a zero array of length `n`, then return it.

```
n=5, add 5 to [1,3]  ->  [0, 5, 5, 5, 0]
```

## When to use this pattern

Many range updates, then read the result once (seat bookings, calendar load, "add X
to every element in [l, r]" repeated). Signal: lots of range-add ops, few/one read.

## Key idea

A range-add to `[l, r]` is "+val at l" and "−val past r". Each update is O(1); one
prefix sum over the boundary marks replays them into the final array. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
