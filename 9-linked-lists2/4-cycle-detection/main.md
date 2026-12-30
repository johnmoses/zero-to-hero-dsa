# Cycle Detection (Floyd's)

`TIER: 1` · **Pattern:** Fast & Slow Pointers (application) ·
**Tags:** Linked List, Two Pointers

> This is the cycle-detection application of **Fast & Slow Pointers**. The full
> pattern walkthrough is the canonical home at
> [`../../8-linked-lists1/3-fast-and-slow-pointers`](../../8-linked-lists1/3-fast-and-slow-pointers).

## A real-world problem
A memory allocator keeps freed blocks in a linked list. A corrupted block points back into the list: **500 blocks** lead to a loop of **1,000** blocks. Is the list corrupted?
**Obvious approach:** walk until the end, giving up after a step cap. Here that burns **1,000,000 steps** and still cannot say whether the list is looping or just very long.
**Why it breaks:** a plain walk has no way to recognize that it is going around again.
**The tool:** Floyd's two pointers reach a verdict in **4,000 pointer reads** here. The fast pointer laps the slow one inside the loop, so they must meet. The full walkthrough lives in [`../../8-linked-lists1/3-fast-and-slow-pointers`](../../8-linked-lists1/3-fast-and-slow-pointers).
**Same idea elsewhere:** circular includes in config files, deadlock detection in wait-for chains, hash-chain corruption checks.
`python main.py` prints the measured numbers.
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
