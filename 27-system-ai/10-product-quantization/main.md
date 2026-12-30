# Product Quantization
`TIER: 1` · **Pattern:** Lossy compression with lookup tables ·
**Tags:** Vector Search, Compression, ANN
## Problem
Store `d`-dimensional float vectors in a few bytes each while still ranking nearest
neighbors well.
**Example**
```
16 floats (64 bytes)  ->  8 codes x 6 bits = 6 bytes     (~10x smaller)
PQ-only recall@10 ~ 0.65;  PQ shortlist of 100 + exact re-rank ~ 1.0
```
## When to use this pattern
The vectors do not fit in memory, or memory bandwidth limits search speed, and
approximate distances are acceptable.
## Key idea
Split each vector into `m` pieces. Give each piece its own k-means codebook. Store only
the nearest centroid id per piece. At query time, build one distance table per piece,
so each stored vector's distance is `m` lookups and additions (asymmetric distance
computation). Fix the accuracy loss by re-ranking a shortlist with exact vectors.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Previous: [`../9-ivf-index`](../9-ivf-index). See [`../../PATTERNS.md`](../../PATTERNS.md).
