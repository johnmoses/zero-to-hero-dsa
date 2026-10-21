# Recursive Tree Algorithms

`TIER: 1` · **Pattern:** Tree Recursion (combine subtree answers) · **Tags:** Tree, Recursion
**See also:** [LeetCode 104 — Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)

## Problem

Compute tree quantities recursively: height, size (node count), and max value.

```
tree 1(2(4),3)  ->  height 3, size 4, max 4
```

## When to use this pattern

Height/depth, counts, sums, "is balanced", diameter, min/max — any value defined in
terms of subtrees. Signal: the answer for a tree is a simple function of its two
subtrees' answers.

## Key idea

One skeleton: base case on `None`, recurse left and right, then combine. Only the
combine step changes between problems. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
