# Segment Tree (Range Sum)

`TIER: 1` · **Pattern:** Segment Tree · **Tags:** Tree, Range Query

## A real-world problem
A dashboard tracks **20,000 sensors**. **2,000 times**, a reading changes and an operator asks for the total of a random range of sensors.
**Obvious approach:** re-add the range on every question. That is **10,139,888 additions**, and each question costs as much as the range is long.
**Why it breaks:** a range total is rebuilt from single readings even though most of the range did not change since the last question.
**The tool:** a segment tree stores the total of every half, quarter, and so on. A change updates one path from a leaf to the root, and a range total combines a few stored pieces. That is **129,190 node visits** for all questions and changes.
**Same idea elsewhere:** range minimum or maximum queries, counting events in a time window, game-board region queries, any 'query a range, change a point' workload.
`python main.py` prints the measured numbers.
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
