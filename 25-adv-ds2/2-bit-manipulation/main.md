# Bit Manipulation (Count Set Bits)

`TIER: 1` · **Pattern:** Bit Manipulation · **Tags:** Bit, Math

## A real-world problem
A permissions table stores **10,000 roles** as 64-bit masks, with only a few flags set in each. How many flags are granted in total? Here: **24,967**.
**Obvious approach:** test all 64 bit positions of every mask. That is **640,000 tests**.
**Why it breaks:** most of the 64 positions are zero, and each test still pays for them.
**The tool:** `n &= n - 1` clears the lowest set bit, so the loop runs once per set bit. That is **24,967 steps** here, and it is faster the sparser the masks are.
**Same idea elsewhere:** feature flags, Bloom filter bit counts, subset enumeration, checking whether a number is a power of two (`n & (n - 1) == 0`).
`python main.py` prints the measured numbers.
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
