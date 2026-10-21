# Two Pointers (opposite ends)

`TIER: 1` · **Pattern:** Two Pointers — opposite ends ·
**Tags:** Array, Two Pointers, Sorted
**See also:** [LeetCode 167 — Two Sum II (sorted input)](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

## Problem

Given a list `nums` sorted ascending and an integer `target`, return the 0-based
indices `(i, j)` with `i < j` of the two values that add up to `target`, or `None`
if no such pair exists.

**Example 1**

```
Input:  nums = [1, 2, 4, 7, 11], target = 9
Output: (1, 3)
Explanation: nums[1] + nums[3] = 2 + 7 = 9.
```

**Example 2**

```
Input:  nums = [1, 2, 3], target = 7
Output: None
Explanation: no pair sums to 7.
```

## When to use this pattern

Reach for opposite-ends Two Pointers when the array is **sorted** (or you can sort
it) and you need a pair/triplet meeting a target, or a symmetric check. Signal
words: "sorted", "two numbers that sum to", "pair with difference", "palindrome".
The sort is what lets one comparison discard a whole half of the choices.

## Key idea

Put `lo` at the start and `hi` at the end. If `nums[lo] + nums[hi]` is too small,
move `lo` up; if too big, move `hi` down; if equal, you're done. Each step discards
a value that cannot belong to any answer, turning brute-force O(n²) into one O(n)
pass. See [`../../PATTERNS.md`](../../PATTERNS.md) for how this connects to others.

## Solution

Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):

```sh
python main.py
```

`main.java` and `main.cpp` are lean ports carrying the same test cases.
