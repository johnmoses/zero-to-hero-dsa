# Bloom Filter
`TIER: 1` · **Pattern:** Probabilistic membership (no false negatives) ·
**Tags:** Hashing, Bit Array, Probabilistic
## A real-world problem
A pipeline embeds **100,000 document chunks** and must skip chunks it has already processed.
**Obvious approach:** remember every chunk id in a set. In CPython that takes about **10,394,520 bytes**, and it grows with the length of the ids.
**Why it breaks:** the pipeline only needs to answer 'seen it?'. It never needs to list the ids or read them back, yet the set stores all of their characters.
**The tool:** a Bloom filter stores a few bits per id: **119,814 bytes** here. It never says 'new' about a chunk it has seen. About **1.0%** of new chunks are wrongly reported as seen, a rate you choose when you size the filter.
**Same idea elsewhere:** web crawlers (visited URLs), databases that skip disk reads for absent keys, cache guards in front of a vector store.
`python main.py` prints the measured numbers.
## Problem
Build a set with `add(item)` and `might_contain(item)` that uses far less memory than
storing the items, by allowing a small, tunable rate of false "yes" answers.
**Example**
```
bf = BloomFilter(expected_items=1000, false_positive_rate=0.01)   # 9,586 bits, 7 hashes
bf.add("doc-1")
bf.might_contain("doc-1")      -> True   (always)
bf.might_contain("never-seen") -> False  (about 99% of the time; otherwise True)
```
## When to use this pattern
You need "have I seen this?" over a set too large to store exactly, and a rare wrong
"yes" is cheap to recover from. Examples: dedupe documents before embedding, skip a
disk or network lookup for keys that are surely absent, crawler visited-URL checks.
Avoid it if you need deletes or cannot tolerate false positives.
## Key idea
`k` hash functions set `k` bits per item. A zero bit proves absence. All ones suggests
presence. Size it with `m = -n ln p / (ln 2)^2` bits and `k = (m / n) ln 2` hashes.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../../12-hash`](../../12-hash). See [`../../PATTERNS.md`](../../PATTERNS.md).
