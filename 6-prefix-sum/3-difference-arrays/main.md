# Difference Arrays

`TIER: 1` · **Pattern:** Prefix Sum / Difference Array · **Tags:** Array, Prefix Sum

## A real-world problem
A retailer applies **1,000 promotions**. Each one covers a range of consecutive products among **10,000**. How many promotion points does each product end up with?
**Obvious approach:** walk the whole range for every promotion and add to each product. That is **2,521,984 increments**, and it grows with the length of the ranges.
**Why it breaks:** the cost depends on how wide each range is, even though only the two ends of a range change anything.
**The tool:** a difference array records `+value` at the start and `-value` just after the end, which is two edits per promotion. One pass of running sums then recovers every product. That is **12,000 operations**.
**Same idea elsewhere:** booking seats across ranges of flights, applying brightness changes to image rows, adding load over time intervals.
`python main.py` prints the measured numbers.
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
