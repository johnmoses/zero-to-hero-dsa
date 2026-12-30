# MinHash and LSH
`TIER: 1` · **Pattern:** Similarity-preserving hashing ·
**Tags:** Hashing, Similarity, Near-Duplicates
## A real-world problem
A team wants to remove near-duplicates from **200 documents** before training. **10 pairs** were planted as copies with a few words changed.
**Obvious approach:** compare every pair of documents. That is **19,900 comparisons**, and it grows with the square of the collection.
**Why it breaks:** almost every pair is unrelated, but each is still compared in full.
**The tool:** reduce each document to a 64-number MinHash signature, split it into 16 bands, and treat documents that share a band as candidates. That leaves **10 candidate pairs**, and **10 of 10** planted duplicates are among them. Verify the candidates with the exact similarity afterwards.
**Same idea elsewhere:** deduplicating web-scale training corpora, plagiarism detection, clustering similar products, near-duplicate image search.
`python main.py` prints the measured numbers.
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
