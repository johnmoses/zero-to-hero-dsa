# HNSW (Hierarchical Navigable Small World)
`TIER: 1` · **Pattern:** Greedy search on a layered proximity graph ·
**Tags:** Vector Search, Graph, ANN
## Problem
Given vectors inserted one at a time and a query, return the `k` nearest ids while computing far fewer distances than a full scan.
**Example**
```
index = HNSW(m=16, ef_construction=100)
for v in vectors: index.add(v)
index.search(query, k=10, ef_search=40)   # ~120 distance computations vs 1,500 for a full scan
```
## When to use this pattern
You need low-latency, high-recall vector search and have RAM for the graph: semantic search, RAG retrieval, online inserts.
## Key idea
Give each vector a random top layer so upper layers are sparse (express links). Search greedily from the top layer down, then widen to a beam of `ef_search` candidates on layer 0. `M` controls links per node, `ef_search` is the recall/latency dial.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../9-ivf-index`](../9-ivf-index) for the clustering alternative. See [`../../PATTERNS.md`](../../PATTERNS.md).
