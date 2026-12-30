# IVF (Inverted File Index)
`TIER: 1` · **Pattern:** Partition then probe (approximate nearest neighbor) ·
**Tags:** Vector Search, Clustering, ANN
## Problem
Given `N` vectors and a query, return the ids of the `k` nearest vectors faster than
scanning all `N`, accepting a small loss in recall.
**Example**
```
index = IVFIndex(nlist=16); index.train(vectors); index.add(vectors)
index.search(query, k=10, nprobe=1)    # scans ~1/16 of the data, lower recall
index.search(query, k=10, nprobe=4)    # scans ~4/16, higher recall
index.search(query, k=10, nprobe=16)   # scans everything = exact search
```
## When to use this pattern
Exact nearest-neighbor search is too slow for your dataset size and approximate
answers are acceptable: semantic search, RAG retrieval, recommendation candidates.
## Key idea
Cluster once with k-means. At query time, rank the centroids, then scan only the lists
of the `nprobe` closest ones. `nprobe` trades recall for latency.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Next: [`../10-product-quantization`](../10-product-quantization) compresses the stored
vectors. See [`../../PATTERNS.md`](../../PATTERNS.md).
