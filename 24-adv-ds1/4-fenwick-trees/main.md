# Fenwick Tree (Binary Indexed Tree)

`TIER: 1` · **Pattern:** Fenwick Tree / BIT · **Tags:** Tree, Prefix Sum, Bit
**See also:** [LeetCode 307 — Range Sum Query (Mutable)](https://leetcode.com/problems/range-sum-query-mutable/)

## Problem

Support `update(i, delta)` and `prefix_sum(i)` (sum of 1..i), both 1-indexed.

```
data [1,3,5,7,9,11]; prefix_sum(3)=9; update(3,+2); prefix_sum(3)=11
```

## When to use this pattern

Prefix sums with point updates, when a segment tree is overkill. Signal words:
"prefix sum + updates", "count of smaller elements", "cumulative frequency". Lighter
than a segment tree, but sum-only.

## Key idea

`i & (-i)` isolates i's lowest set bit — the size of the block `tree[i]` covers.
Update adds that bit to climb; prefix-sum subtracts it to jump back. One jump per set
bit → O(log n). See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
