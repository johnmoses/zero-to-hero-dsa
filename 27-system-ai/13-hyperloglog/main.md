# HyperLogLog
`TIER: 1` · **Pattern:** Cardinality estimation from rare hash patterns ·
**Tags:** Hashing, Streaming, Probabilistic
## A real-world problem
A site wants **unique visitors today** from **200,000 page views**. The true number is **57,905**.
**Obvious approach:** store every visitor id in a set. In CPython that is about **5,676,744 bytes**, and it grows with every new visitor.
**Why it breaks:** the answer is one number. The set keeps every id so that it could answer questions nobody asked.
**The tool:** HyperLogLog hashes each visitor and records, in one of 1,024 registers, the longest run of leading zero bits seen. A rare long run implies many distinct items. That is **1,024 registers** (one byte each when stored compactly) and an estimate of **60,568**, off by **4.6%**. Sketches from different servers merge with an element-wise max.
**Same idea elsewhere:** distinct users per day, unique search queries, distinct IPs seen by a firewall, Redis `PFCOUNT`.
`python main.py` prints the measured numbers.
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
