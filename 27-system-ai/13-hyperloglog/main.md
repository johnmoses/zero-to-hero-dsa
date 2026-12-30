# HyperLogLog
`TIER: 1` · **Pattern:** Cardinality estimation from rare hash patterns ·
**Tags:** Hashing, Streaming, Probabilistic
## Problem
After many `add(item)` calls, return the approximate number of distinct items in tiny fixed memory.
**Example**
```
hll = HyperLogLog(p=10)      # 1,024 registers
100,000 distinct items added (with repeats) -> count() ~ 100,000 +/- 3%
```
## When to use this pattern
You need unique counts over a huge stream and a few percent of error is fine: unique visitors, distinct queries, distinct documents.
## Key idea
The longest run of leading zeros in hashed items grows with the number of distinct items. Split into `2^p` registers that each keep the maximum rank, combine them with a harmonic mean, and merge sketches with an element-wise max.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../12-count-min-sketch`](../12-count-min-sketch). See [`../../PATTERNS.md`](../../PATTERNS.md).
