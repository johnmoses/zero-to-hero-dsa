# Chapter 27: Systems and AI
## Why this matters
A retrieval-augmented generation service has to skip duplicate documents, find the nearest embeddings, combine keyword and vector results, stay under a rate limit, batch GPU calls, and spread an index over servers. Each of these is a data structure from this repository: an IVF index scans about 540 of 2,000 vectors per query, and HNSW about 160 of 1,500, where a full scan reads them all.
## Objective
Recognize the data structures inside AI and distributed systems, and size them by their trade-offs.
## Key results
By the end of this chapter you can:
1. Explain, for Bloom filter, Count-Min sketch, and HyperLogLog, what each answers, what it cannot answer, and which error it makes.
2. Compare brute-force search, IVF, HNSW, and product quantization on memory, latency, and recall, using the numbers each topic prints.
3. Rebuild `reciprocal_rank_fusion` and the token bucket from blank files.
4. Given a system with a hot key, a rate limit, and a growing cluster, choose among caching, a token bucket, and consistent hashing, and justify each.

Check yourself: run `./run_tests.sh 27-system-ai`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [System Design Basics](../2-system-design-basics) — Reference
- [Caching Strategies](../3-caching-strategies) — Reference
- [Database Fundamentals](../4-database-fundamentals) — Reference
- [Real World Applications of Systems and AI](../7-real-world-applications) — Reference
- [Bloom Filter](../8-bloom-filter) — Tier 1 · Probabilistic membership (no false negatives) · measured demo
- [IVF (Inverted File Index)](../9-ivf-index) — Tier 1 · Partition then probe (approximate nearest neighbor) · measured demo
- [Product Quantization](../10-product-quantization) — Tier 1 · Lossy compression with lookup tables · measured demo
- [HNSW (Hierarchical Navigable Small World)](../11-hnsw) — Tier 1 · Greedy search on a layered proximity graph · measured demo
- [Count-Min Sketch](../12-count-min-sketch) — Tier 1 · Probabilistic frequency counting · measured demo
- [HyperLogLog](../13-hyperloglog) — Tier 1 · Cardinality estimation from rare hash patterns · measured demo
- [MinHash and LSH](../14-minhash-lsh) — Tier 1 · Similarity-preserving hashing · measured demo
- [k-d Tree](../15-kd-tree) — Tier 1 · Spatial partitioning with pruning · measured demo
- [Hybrid Retrieval (Reciprocal Rank Fusion)](../16-hybrid-retrieval-rrf) — Tier 1 · Rank fusion · measured demo
- [Token Bucket Rate Limiter](../17-token-bucket) — Tier 1 · Lazy refill counter · measured demo
- [Consistent Hashing](../18-consistent-hashing) — Tier 1 · Hash ring with virtual nodes · measured demo
- [Dynamic Batching](../19-dynamic-batching) — Tier 1 · Size-or-timeout batching · measured demo
## Reference: Introduction to Systems and AI

### Introduction

This chapter provides an overview of system design and artificial intelligence (AI), bridging foundational principles of scalable systems with the foundational mathematics and algorithms powering AI. It sets the stage for designing robust systems and understanding core AI technologies.

### Details

The chapter covers:

- Basics of system design including key components and considerations.
- Fundamental caching strategies that improve system performance.
- Database fundamentals crucial for data storage and retrieval.
- Mathematical foundations of AI to support machine learning algorithms.
- Core machine learning algorithms and their applications.
- Real-world examples illustrating system and AI integration.

The focus is on understanding how system engineering and AI intersect to create scalable and intelligent applications.

### Examples

The chapter introduces use cases, such as:

- Designing scalable web services.
- Implementing caching layers.
- Building AI models with mathematical rigor.
- Deploying machine learning in real-world systems.

### Key Concepts

- System components and architecture.
- Performance optimization with caching.
- Data management with databases.
- AI math essentials: linear algebra, probability, optimization.
- Popular ML algorithms like decision trees, k-NN, neural networks.
- Practical considerations for deploying AI-powered systems.

### Summary

Understanding systems and AI fundamentals empowers you to architect efficient, scalable, and intelligent applications that leverage the strengths of both domains.
