# Complex Linked List Manipulations (Reverse a Doubly Linked List)

`TIER: 1` · **Pattern:** In-place pointer rewiring · **Tags:** Linked List
**See also:** [LeetCode 206 — Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)

## Problem

Reverse a doubly linked list and return the new head.

```
1 <-> 2 <-> 3  ->  3 <-> 2 <-> 1
```

## When to use this pattern

Reverse, swap pairs, rotate, reorder — any "rearrange the links, don't rebuild the
list" task. Signal words: "reverse in place", "O(1) space", "re-link the nodes".

## Key idea

For a doubly linked list, reversing is swapping each node's `prev` and `next` as you
walk; the last node visited is the new head. O(1) space. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
