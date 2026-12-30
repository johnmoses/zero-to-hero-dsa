# Kadane's Maximum Subarray

`TIER: 1` · **Pattern:** Running-State DP (extend vs. restart) ·
**Tags:** Array, Dynamic Programming

## A real-world problem
A trading desk records its profit or loss for each of **3,000 consecutive days**. Which stretch of back-to-back days made the most money?
**Obvious approach:** try every start day and every end day, adding up each stretch. That is **4,501,500 additions**, and it grows with the square of the number of days.
**Why it breaks:** neighboring stretches share almost all of their days, yet each one is added up from scratch.
**The tool:** carry one running value, the best stretch that ends today. Each day either extends yesterday's stretch or starts a new one. That is **3,000 steps**, one per day.
**Same idea elsewhere:** the best run of positive sentiment in a feed, the busiest stretch of a sensor reading, the best contiguous segment in any time series.
`python main.py` prints the measured numbers.
## Problem

Given an integer list `nums`, return the largest sum obtainable from any
**contiguous** subarray (a run of adjacent elements — you cannot skip around).
A subarray must contain at least one element.

**Example 1**

```
Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6
Explanation: the run [4, -1, 2, 1] sums to 6.
```

**Example 2**

```
Input:  nums = [1, 2, 3]
Output: 6
Explanation: take the whole array.
```

**Example 3**

```
Input:  nums = [-3, -1, -2]
Output: -1
Explanation: all negative, so take the least-bad single element.
```

**Edge case (this repo's contract)**

```
Input:  nums = []
Output: 0
```

## When to use this pattern

Reach for Kadane / Running-State DP when a problem asks for the best (max, min, or
longest) over all **contiguous** subarrays or substrings. Signal words:
"contiguous subarray", "maximum sum", "best window", "largest ___ subarray". If the
pieces must be adjacent and you're optimizing something, this is usually the tool.

## Key idea

Walk left to right carrying one value: the best sum of a run that *ends at the
current element*. At each element, choose **extend** (`running + x`) or **restart**
(`x`), whichever is larger. The answer is the best such value ever seen. See
[`../../PATTERNS.md`](../../PATTERNS.md) for how this pattern connects to others.

## Solution

The full walkthrough — key idea, the seed-with-`nums[0]` trap, why-commented code,
and annotated tests — lives in [`main.py`](./main.py). Run the self-tests:

```sh
python main.py
```

`main.java` and `main.cpp` are lean ports carrying the same test cases; they point
back here and to `main.py` rather than repeating the explanation.
