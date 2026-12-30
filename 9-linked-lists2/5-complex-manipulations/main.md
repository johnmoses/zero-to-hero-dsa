# Complex Linked List Manipulations (Reverse a Doubly Linked List)

`TIER: 1` · **Pattern:** In-place pointer rewiring · **Tags:** Linked List

## A real-world problem
A music app holds a queue of **100,000 songs** as a doubly linked list. The user taps 'reverse'.
**Obvious approach:** copy the songs into a new list in reverse order. That allocates **100,000 new nodes** and needs memory for a second copy.
**Why it breaks:** the songs are already linked. Only the direction of the links has to change, not the songs.
**The tool:** walk the list once and swap each node's `prev` and `next`. That allocates **0 new nodes**, uses constant extra memory, and takes one pass.
**Same idea elsewhere:** undoing and redoing history, reversing a packet chain, flipping a playlist or a log in memory-tight systems.
`python main.py` prints the measured numbers.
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
