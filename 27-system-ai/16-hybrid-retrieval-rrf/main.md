# Hybrid Retrieval (Reciprocal Rank Fusion)
`TIER: 1` · **Pattern:** Rank fusion ·
**Tags:** Retrieval, Heap, Merge
## A real-world problem
Hybrid search combines a keyword engine (scores from 5 to 20) with a vector engine (scores from 0 to 1) over **5 documents**. Document `c` is strong in both lists.
**Obvious approach:** add the two scores. The order is **identical to keyword-only search in 5 of 5 positions**. The vector engine changed nothing, and document `a` wins.
**Why it breaks:** the two score scales are not comparable. The keyword score is about 20 times larger, so it decides every comparison.
**The tool:** reciprocal rank fusion gives each document `1 / (60 + rank)` points per list and sums them. It ignores the scales and rewards agreement, so document `c` ranks first.
**Same idea elsewhere:** BM25 plus embeddings in RAG, merging results from several shards, combining image and text search, merging sorted streams with a heap.
`python main.py` prints the measured numbers.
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
