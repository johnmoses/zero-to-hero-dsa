# Cycle Detection (Floyd's)

`TIER: 1` · **Pattern:** Fast & Slow Pointers (application) ·
**Tags:** Linked List, Two Pointers
**See also:** [LeetCode 141 — Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)

> This is the cycle-detection application of **Fast & Slow Pointers**. The full
> pattern walkthrough is the canonical home at
> [`../../8-linked-lists1/3-fast-and-slow-pointers`](../../8-linked-lists1/3-fast-and-slow-pointers).

## Problem

Return `True` iff the linked list contains a cycle.

```
1 -> 2 -> 3 -> (back to 2)  -> True
1 -> 2 -> 3 -> None         -> False
```

## Key idea

Slow +1, fast +2. A loop makes fast lap slow so they meet; no loop and fast runs off
the end. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
