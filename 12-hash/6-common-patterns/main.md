# Hashing for O(1) Lookup

`TIER: 1` · **Pattern:** Hash Map as memory (complement lookup) ·
**Tags:** Array, Hash Table

## The engine (real-world problem)
A bank statement is off by an exact amount. You suspect **two ledger entries were
mis-posted**. Which two of **3,000 entries** add up to the gap?
**Obvious approach:** try every pair. In our run that is about **4.5 million** additions,
and it grows with the square of the ledger size.
**Why it breaks:** for each entry the question is really "does the partner I need already
exist?", and a scan answers that by looking at everything again.
**The tool:** remember each amount as you go in a dictionary. For each entry, ask whether
`gap - amount` was already seen. That is **at most 3,000 lookups**.
**Same idea elsewhere:** deduplicating a payment stream ("have I seen this event id?").
`python main.py` prints the measured numbers.
## Problem

Given a list `nums` (in any order) and an integer `target`, return the 0-based
indices `(i, j)` of the two values that add up to `target`, or `None` if none.

**Example 1**

```
Input:  nums = [2, 7, 11, 15], target = 9
Output: (0, 1)
Explanation: nums[0] + nums[1] = 2 + 7 = 9.
```

**Example 2**

```
Input:  nums = [3, 3], target = 6
Output: (0, 1)
Explanation: the two distinct 3s pair up.
```

## When to use this pattern

Reach for a hash map whenever you ask "have I seen this before?" or "does the thing
I need already exist?" Signal words: "find a pair/complement", "contains a
duplicate", "count occurrences", "group by", "first unique character".

## Key idea

Walk once. For each `num`, its partner is `complement = target - num`. Ask the map
whether that complement was already seen; if so, you have the pair. Otherwise record
`num -> index` so a later element can find it. One pass, O(n) time, O(n) space.

**Contrast with the sorted version** in
[`../../5-two-pointers/2-two-pointers-technique`](../../5-two-pointers/2-two-pointers-technique):
sorted input → two pointers in O(1) space; unsorted input (and we need original
indices) → hashing. Same problem, different tool because the input's shape changed.
See [`../../PATTERNS.md`](../../PATTERNS.md) for how this connects to others.

## Solution

Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):

```sh
python main.py
```

`main.java` and `main.cpp` are lean ports carrying the same test cases.
