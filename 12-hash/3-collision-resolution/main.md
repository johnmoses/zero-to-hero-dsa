# Collision Resolution
`TIER: 2` · Reference

## Where you meet this
Two different users hash to the same bucket. A table can keep a small list in each bucket (chaining, as in this topic's `HashMap`) or probe for the next free slot.
**Why it matters:** Collisions are normal. How a table handles them sets its worst-case cost.
**Next:** [Hash map operations](../4-hash-map-operations).
## Introduction
Collisions occur when multiple keys hash to the same index. Collision resolution strategies ensure data integrity and efficient retrieval.

## Details
Common methods:

- **Chaining:** Store colliding elements in linked lists at the bucket.  
- **Open addressing:** Probe for next available slot using linear or quadratic probing, or double hashing.

Good collision resolution minimizes performance degradation.

## Examples
Hash map using chaining to manage collisions.

## Key Concepts
- Chaining uses linked data structures per bucket.  
- Open addressing searches for free slots.  
- Both maintain average constant-time operations.

## Summary
Effective collision resolution is vital for reliable and fast hash table operations.
