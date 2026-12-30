# Count-Min Sketch
`TIER: 1` · **Pattern:** Probabilistic frequency counting ·
**Tags:** Hashing, Streaming, Probabilistic
## Problem
Support `add(item)` and `estimate(item)` in fixed memory, for streams too large for a hash map.
**Example**
```
cms = CountMinSketch(epsilon=0.01, delta=0.01)   # 5 rows x 272 counters
cms.add("q1", 40); cms.estimate("q1") -> 40 or slightly more, never less
```
## When to use this pattern
You count frequencies over a huge or high-cardinality stream: heavy hitters, trending queries, per-key request counts.
## Key idea
`depth` rows of `width` counters, one hash per row. Add increments one counter per row. Estimate takes the minimum across rows. Collisions only add, so estimates never undercount. Error is at most `eps * N` with probability `1 - delta`.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../8-bloom-filter`](../8-bloom-filter) (membership) and [`../13-hyperloglog`](../13-hyperloglog) (distinct counts). See [`../../PATTERNS.md`](../../PATTERNS.md).
