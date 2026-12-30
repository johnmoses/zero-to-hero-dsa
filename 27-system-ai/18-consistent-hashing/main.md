# Consistent Hashing
`TIER: 1` · **Pattern:** Hash ring with virtual nodes ·
**Tags:** Hashing, Sharding, Distributed Systems
## A real-world problem
A vector index with **10,000 keys** is spread over 4 servers. You add a fifth.
**Obvious approach:** assign keys with `hash(key) % N`. Going from 4 to 5 servers moves **8,039 keys**, which all have to be copied.
**Why it breaks:** changing N changes the answer for almost every key, not only for the ones the new server should take.
**The tool:** place servers at many points on a hash ring, and give each key to the next server clockwise. A new server only takes the arcs just before its points: **2,043 keys moved**, all of them to the new server.
**Same idea elsewhere:** distributed caches, sharded databases, sticky load balancing, assigning shards of a vector index.
`python main.py` prints the measured numbers.
## Problem
Map keys to nodes so that adding or removing a node relocates as few keys as possible.
**Example**
```
4 -> 5 nodes:  hash(key) % N moves ~80% of keys;  a ring moves ~20%, all to the new node
```
## When to use this pattern
Sharding a vector index or cache, sticky load balancing, any cluster where nodes come and go.
## Key idea
Hash nodes to many points (virtual nodes) on a ring. A key belongs to the first node point at or after its hash, wrapping around. Keep the points in a sorted list and binary search.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../2-system-design-basics`](../2-system-design-basics) and [`../../12-hash`](../../12-hash). See [`../../PATTERNS.md`](../../PATTERNS.md).
