# IVF (Inverted File Index)
`TIER: 1` · **Pattern:** Partition then probe (approximate nearest neighbor) ·
**Tags:** Vector Search, Clustering, ANN
## A real-world problem
A semantic search service holds **2,000 embeddings** (a small stand-in for millions). Each query must return its 10 nearest neighbors.
**Obvious approach:** compare the query with every stored vector. That is **2,000 comparisons per query**, so latency grows in step with the collection.
**Why it breaks:** a query is close to only a few regions of the space, yet every region is checked.
**The tool:** cluster the vectors once with k-means. For each query, rank the cluster centers and scan only the nearest 4 clusters. That is about **538 comparisons per query** at **100% recall**. Raising `nprobe` buys recall with latency.
**Same idea elsewhere:** FAISS and Milvus IVF indexes, the first stage of large-scale RAG retrieval, recommendation candidate generation.
`python main.py` prints the measured numbers.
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
