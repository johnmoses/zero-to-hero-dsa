# Count-Min Sketch
`TIER: 1` · **Pattern:** Probabilistic frequency counting ·
**Tags:** Hashing, Streaming, Probabilistic
## A real-world problem
A search service logs **100,000 queries** a day. It wants the counts of the most popular queries.
**Obvious approach:** keep a dictionary with one entry per distinct query: **19,814 entries**, growing with every new query string.
**Why it breaks:** most queries appear once or twice and are never asked about, yet each keeps an entry forever.
**The tool:** a Count-Min sketch keeps a fixed grid of **2,720 counters**. Each query adds one to one counter per row, and an estimate takes the minimum across rows. It never undercounts, and in our run the top 10 queries were overestimated by at most **9.2%**.
**Same idea elsewhere:** trending hashtags, per-client request counts, frequent n-grams in a text corpus, heavy hitters in network traffic.
`python main.py` prints the measured numbers.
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
