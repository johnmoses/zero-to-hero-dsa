# Monotonic Stack Applications (Daily Temperatures)

`TIER: 1` · **Pattern:** Monotonic Stack (application) · **Tags:** Stack, Array

> This applies the **Monotonic Stack** pattern to a distance-flavored problem. The
> full pattern walkthrough is the canonical home at
> [`../../11-stacks-queues2/2-monotonic-stacks`](../../11-stacks-queues2/2-monotonic-stacks).

## A real-world problem
A weather service has **3,000 days** of temperatures from a long cooling trend. For each day, how many days until a warmer day?
**Obvious approach:** scan forward from every day until a warmer one appears. In a cooling trend most scans reach the end: **4,498,500 comparisons**.
**Why it breaks:** the scans overlap, and almost all the work is repeated.
**The tool:** keep a stack of days still waiting for a warmer day. A new temperature answers every cooler day on the stack, then joins it. Each day is pushed and popped once, so that is **at most 6,000 operations**. The full explanation lives in [`../../11-stacks-queues2/2-monotonic-stacks`](../../11-stacks-queues2/2-monotonic-stacks).
**Same idea elsewhere:** stock span, next greater element, the largest rectangle in a histogram, and trapping rain water.
`python main.py` prints the measured numbers.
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
