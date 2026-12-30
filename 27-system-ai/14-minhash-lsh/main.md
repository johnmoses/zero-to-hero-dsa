# MinHash and LSH
`TIER: 1` · **Pattern:** Similarity-preserving hashing ·
**Tags:** Hashing, Similarity, Near-Duplicates
## Problem
Find near-duplicate documents (high Jaccard similarity) without comparing every pair.
**Example**
```
doc A and doc B differ by 2% of words -> Jaccard ~ 0.85
MinHash signature of 64 numbers estimates it; LSH bands surface the pair as a candidate
```
## When to use this pattern
You dedupe or cluster large collections: training corpora, RAG chunks, web pages.
## Key idea
The chance two sets share the same minimum hash equals their Jaccard similarity, so matching signature positions estimate it. Banding the signature (`b` bands of `r` rows) makes similar items collide in some bucket, with a threshold near `(1/b)^(1/r)`.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../8-bloom-filter`](../8-bloom-filter). See [`../../PATTERNS.md`](../../PATTERNS.md).
