# Hash Functions
`TIER: 2` · Reference

## Where you meet this
A user id such as `alice@example.com` must become a bucket number in a table. A hash function turns any key into an integer. A poor one sends many keys to the same bucket and slows lookups.
**Why it matters:** A good hash function is fast and spreads keys evenly.
**Next:** [Collision resolution](../3-collision-resolution).
## Introduction
Hash functions deterministically convert data (keys) into hash codes used to index hash tables.

## Details
A good hash function is fast to compute, uniformly distributes keys, and minimizes collisions.

Common hash functions include modular arithmetic, multiplicative hash, and cryptographic hashes.

## Examples
Simple modulo hash to map integer keys.

## Key Concepts
- Determinism: same input yields same hash code.  
- Uniform distribution avoids clustering.  
- Minimized collisions improve performance.

## Summary
Hash function design is crucial for the efficiency and reliability of hashing-based data structures.
