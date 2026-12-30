# Bloom Filter
`TIER: 1` · **Pattern:** Probabilistic membership (no false negatives) ·
**Tags:** Hashing, Bit Array, Probabilistic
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
