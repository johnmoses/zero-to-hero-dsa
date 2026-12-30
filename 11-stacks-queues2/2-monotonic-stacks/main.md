# Monotonic Stack

`TIER: 1` · **Pattern:** Monotonic Stack (canonical home) · **Tags:** Stack, Array

## A real-world problem
A stock's price fell almost every day for **5,000 days**. For each day, what is the next price that is higher than that day's?
**Obvious approach:** scan forward from every day until a higher price shows up. In a long sell-off most scans reach the end, so that is **12,497,500 comparisons**.
**Why it breaks:** the scans overlap heavily. Day 10's answer is usually found while working out day 11's, yet nothing is reused.
**The tool:** keep a stack of days still waiting for a higher price. When a new price arrives, it answers every waiting day that is cheaper, and those days leave the stack. Each day is pushed once and popped once, so that is **at most 10,000 operations**.
**Same idea elsewhere:** days until a warmer temperature, the stock span problem, the largest rectangle in a histogram, and matching brackets.
`python main.py` prints the measured numbers.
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
