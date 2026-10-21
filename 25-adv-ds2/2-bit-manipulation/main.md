# Bit Manipulation (Count Set Bits)

`TIER: 1` · **Pattern:** Bit Manipulation · **Tags:** Bit, Math
**See also:** [LeetCode 191 — Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/)

## Problem

Count the 1-bits in a non-negative integer's binary form (popcount).

```
29 = 0b11101 -> 4        0 -> 0        255 -> 8
```

## When to use this pattern

Flags/subsets packed in an int, parity, powers of two, "count bits", XOR tricks.
Signal words: bit constraints, subsets up to ~20 elements, "without extra space".

## Key idea

Brian Kernighan: `n & (n - 1)` clears the lowest set bit, so one loop iteration per
set bit beats scanning all 32/64 positions. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
