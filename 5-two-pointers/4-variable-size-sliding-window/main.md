# Variable-Size Sliding Window

`TIER: 1` · **Pattern:** Sliding Window — variable size ·
**Tags:** Array, Sliding Window, Two Pointers

## The engine (real-world problem)
An API gateway logs requests per second. Operations wants the **shortest stretch of
consecutive seconds that used up a 50,000-request budget**, which is the fastest burst.
**Obvious approach:** from every start second, keep adding seconds until the budget is
reached. On 5,000 seconds of data that is about **4.5 million additions**, and it grows
with both the data size and the length of the burst.
**Why it breaks:** every start second repeats most of the work of the one before it.
Moving the start by one second throws away a sum you almost already had.
**The tool:** a window that grows on the right and shrinks on the left reuses that sum.
Each element enters once and leaves at most once, so the cost is at most **10,000
operations**. `python main.py` prints the measured numbers.
## Problem

Given a positive integer `target` and a list `nums` of positive integers, return
the length of the **shortest** contiguous subarray whose sum is `>= target`, or `0`
if no such subarray exists.

**Example 1**

```
Input:  target = 7, nums = [2, 3, 1, 2, 4, 3]
Output: 2
Explanation: [4, 3] sums to 7 and has length 2 — the shortest.
```

**Example 2**

```
Input:  target = 11, nums = [1, 1, 1]
Output: 0
Explanation: the whole array sums to 3 < 11.
```

## When to use this pattern

Reach for a variable window for the **longest/shortest** contiguous run satisfying a
constraint, when adding an element pushes a running quantity monotonically one way.
Signal words: "smallest subarray with sum >=", "longest substring with at most K
distinct", "minimum window containing".

## Key idea

Two pointers bound the window. Move `end` to **grow** until the window is valid, then
**shrink** from `start` while it stays valid, recording the tightest length. Because
the values are positive, adding only increases the sum and removing only decreases
it — that monotonicity makes one sweep correct. See
[`../../PATTERNS.md`](../../PATTERNS.md) for how this connects to others.

## Solution

Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):

```sh
python main.py
```

`main.java` and `main.cpp` are lean ports carrying the same test cases.
