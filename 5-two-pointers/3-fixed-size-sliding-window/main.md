# Fixed-Size Sliding Window

`TIER: 1` · **Pattern:** Sliding Window — fixed size ·
**Tags:** Array, Sliding Window

## A real-world problem
A monitoring system stores CPU load once a minute, **100,000 readings** in all. Which **60-minute stretch** was the busiest?
**Obvious approach:** re-add all 60 readings for every possible start minute. That is **5,996,460 additions**.
**Why it breaks:** two neighboring windows share 60 minus one readings, yet the second one is added up from scratch.
**The tool:** slide the window: add the reading that enters, subtract the one that leaves. That is **at most 200,000 operations**, and it does not depend on the window size.
**Same idea elsewhere:** moving averages on dashboards, the best week of sales, peak request volume over any hour.
`python main.py` prints the measured numbers.
## Problem

Given a list `nums` and an integer `k` (with `1 <= k <= len(nums)`), return the
largest sum of any contiguous subarray of length exactly `k`.

**Example 1**

```
Input:  nums = [2, 1, 5, 1, 3, 2], k = 3
Output: 9
Explanation: the window [5, 1, 3] sums to 9.
```

**Example 2**

```
Input:  nums = [1, 2, 3, 4], k = 2
Output: 7
Explanation: the window [3, 4] sums to 7.
```

## When to use this pattern

Reach for a fixed window when you need max/min/sum/average over every contiguous
block of a **given length k**. Signal words: "subarray of size k", "window of
length k", "every k consecutive", "max average of k elements".

## Key idea

Sum the first window once. To move one step right, add the entering element and
subtract the leaving one — an O(1) update per slide, so the whole scan is O(n)
instead of the naive O(n·k). The fixed width is what makes add-one/drop-one work.
See [`../../PATTERNS.md`](../../PATTERNS.md) for how this connects to others.

## Solution

Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):

```sh
python main.py
```

`main.java` and `main.cpp` are lean ports carrying the same test cases.
