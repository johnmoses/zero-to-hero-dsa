# Product Quantization
`TIER: 1` · **Pattern:** Lossy compression with lookup tables ·
**Tags:** Vector Search, Compression, ANN
## A real-world problem
A vector database stores **16-dimensional** float vectors. At 100 million vectors, memory is the limit.
**Obvious approach:** store each vector as float32. That is **64 bytes per vector**, 6.4 GB for 100 million.
**Why it breaks:** the exact floats are more precision than a nearest-neighbor ranking needs, and every distance reads all of them.
**The tool:** split each vector into 8 pieces and store only the id of the nearest centroid of each piece: **6 bytes per vector**, **10x smaller**. Distances come from small lookup tables. PQ alone keeps about **73%** of the true neighbors. Re-ranking a shortlist of 100 with the exact vectors raises that to **100%** in our run.
**Same idea elsewhere:** FAISS IndexIVFPQ, ScaNN, the compressed tier of most vector databases, compressing embeddings for on-device search.
`python main.py` prints the measured numbers.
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
