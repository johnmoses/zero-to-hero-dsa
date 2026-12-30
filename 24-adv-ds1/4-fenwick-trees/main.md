# Fenwick Tree (Binary Indexed Tree)

`TIER: 1` · **Pattern:** Fenwick Tree / BIT · **Tags:** Tree, Prefix Sum, Bit

## A real-world problem
A shop records daily sales for **10,000 days**. **1,000 times**, a past day is corrected, and the cumulative total up to some day is read.
**Obvious approach:** keep a prefix-total array and rewrite every later entry on each correction. That is **5,253,434 writes**.
**Why it breaks:** a correction on day d changes the total of every later day, so the array pays for all of them, even though only a few totals are asked for.
**The tool:** a Fenwick tree stores partial totals over blocks whose size is a power of two. A correction touches about log2(n) blocks, and a prefix total adds about log2(n) blocks. That is **20,981 touches** for all corrections and reads.
**Same idea elsewhere:** running leaderboards, counting how many items are smaller than x, order-statistics, cumulative frequency tables.
`python main.py` prints the measured numbers.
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
