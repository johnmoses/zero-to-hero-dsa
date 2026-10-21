# Segment Tree (Range Sum)

`TIER: 1` · **Pattern:** Segment Tree · **Tags:** Tree, Range Query
**See also:** [LeetCode 307 — Range Sum Query (Mutable)](https://leetcode.com/problems/range-sum-query-mutable/)

## Problem

Support `range_sum(l, r)` and point `update(i, val)` on an array.

```
[1,3,5,7,9,11]; sum(1,3)=15; update(1,10); sum(1,3)=22
```

## When to use this pattern

Many interleaved updates **and** range queries (sum/min/max/gcd) on a mutable array.
Signal words: "range query with updates", "mutable range aggregate". (Static array →
plain prefix sum; sum-only → Fenwick is lighter.)

## Key idea

Each node holds the aggregate of a segment; children split it in half. A query returns
fully-covered nodes and recurses only on partial overlaps; an update walks one
root-to-leaf path and re-aggregates upward. Both O(log n). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
