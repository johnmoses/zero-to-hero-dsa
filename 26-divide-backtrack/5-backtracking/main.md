# Backtracking (N-Queens)

`TIER: 1` · **Pattern:** DFS / Backtracking (canonical home) · **Tags:** Backtracking, Recursion
**See also:** [LeetCode 51 — N-Queens](https://leetcode.com/problems/n-queens/)

## Problem

Count the ways to place `N` queens on an `N×N` board so none attack another (no
shared row, column, or diagonal).

```
n = 1 -> 1    n = 4 -> 2    n = 8 -> 92
```

## When to use this pattern

Enumerate/count all valid configurations, or find one. Signal words: "all
permutations/combinations/subsets", "place N things so that...", "generate every
valid...".

## Key idea

Place one queen per row; try each safe column; mark, recurse, then **un-mark** before
the next try. The choose → recurse → un-choose skeleton explores every arrangement
while pruning attacked branches. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
