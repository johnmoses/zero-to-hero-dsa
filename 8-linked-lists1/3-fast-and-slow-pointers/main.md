# Fast & Slow Pointers

`TIER: 1` · **Pattern:** Fast & Slow Pointers (canonical home) ·
**Tags:** Linked List, Two Pointers
**See also:** [LeetCode 876 — Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/),
[LeetCode 141 — Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)

## Problem

Two classics with one technique:
- `find_middle(head)` — return the middle node (second middle for even length).
- `has_cycle(head)` — does the list contain a loop? (Floyd's tortoise & hare.)

```
find_middle([1,2,3,4,5]) -> node 3
has_cycle(straight list) -> False ; has_cycle(looped list) -> True
```

## When to use this pattern

Linked list / sequence where you need the middle, the k-th from the end, or cycle
detection in O(1) space. Signal words: "find the middle", "detect a cycle", "without
extra space", "in one pass".

## Key idea

Slow moves +1, fast +2, so the gap grows by one each step. When fast reaches the
end, slow is at the middle; inside a loop the gap wraps and the two collide. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
