# Variable-Size Sliding Window

`TIER: 1` · **Pattern:** Sliding Window — variable size ·
**Tags:** Array, Sliding Window, Two Pointers
**See also:** [LeetCode 209 — Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)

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
