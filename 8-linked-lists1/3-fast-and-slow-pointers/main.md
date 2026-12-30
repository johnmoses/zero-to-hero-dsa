# Fast & Slow Pointers

`TIER: 1` · **Pattern:** Fast & Slow Pointers (canonical home) ·
**Tags:** Linked List, Two Pointers

## A real-world problem
A job scheduler chains **100,000 tasks** in a linked list. A bad config makes the last task point back to the middle, so the scheduler would run forever. Can we detect the loop?
**Obvious approach:** remember every task visited and stop when one repeats. That stores **100,000 entries**, as much memory as the chain itself.
**Why it breaks:** the question is only whether a loop exists. Storing the whole history answers much more than that.
**The tool:** move a slow pointer one step and a fast pointer two steps. In a loop the fast one laps the slow one and they meet. That needs **2 references** of extra memory, and the same trick finds the middle of a list in one pass.
**Same idea elsewhere:** detecting circular dependencies in configs, finding the start of a repeating sequence, finding the midpoint of data you can only walk once.
`python main.py` prints the measured numbers.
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
