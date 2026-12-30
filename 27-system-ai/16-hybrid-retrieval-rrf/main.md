# Hybrid Retrieval (Reciprocal Rank Fusion)
`TIER: 1` · **Pattern:** Rank fusion ·
**Tags:** Retrieval, Heap, Merge
## Problem
Merge several ranked lists of document ids into one ranking, even when their scores are not comparable.
**Example**
```
keyword = [d1, d2, d3];  vector = [d3, d1, d4]
fused   = [d1, d3, d2, d4]
```
## When to use this pattern
You combine keyword (BM25) and vector search, multiple indexes, or rerankers. Also: merging sorted streams with a heap.
## Key idea
Each list gives a document `1 / (k + rank)` points (default `k = 60`). Sum across lists and sort. Documents that rank well in several lists beat a single #1. For lists on the same scale, a heap merges `k` sorted lists in `O(N log k)`.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../../18-heaps`](../../18-heaps). See [`../../PATTERNS.md`](../../PATTERNS.md).
