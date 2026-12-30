# Chapter 12: Hashing
## Why this matters
A bank statement is off by an exact amount, and two of 3,000 ledger entries were mis-posted. Checking every pair takes about 4.5 million additions. Remembering each amount in a dictionary takes at most 3,000 lookups.
## Objective
Use hash maps and sets for constant-time average lookups, and understand what can go wrong with collisions and weak hash functions.
## Key results
By the end of this chapter you can:
1. Explain how a hash table maps a key to a bucket, what a collision is, and how chaining and open addressing resolve one (`3-collision-resolution`).
2. Rebuild `two_sum` from a blank file, and explain why checking for the complement before inserting handles `[3, 3]`.
3. Explain the measured gap in `6-common-patterns`: about 4.5 million pair checks versus at most 3,000 lookups.
4. State the average and worst-case cost of a lookup, and what input makes the worst case happen.

Check yourself: run `./run_tests.sh 12-hash`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Hash Functions](../2-hash-functions) — Reference
- [Collision Resolution](../3-collision-resolution) — Reference
- [Introduction to Hashing](../4-hash-map-operations) — Reference
- [Hash Functions](../5-hash-set-usage) — Reference
- [Hashing for O(1) Lookup](../6-common-patterns) — Tier 1 · Hash Map as memory (complement lookup) · measured demo
## Reference: Introduction to Hashing

### Introduction
Hashing is a technique that maps data to fixed-size values (hash codes), enabling efficient data retrieval.

Python's `dict` class has an abstraction called `dictionary` in which unique keys are mapped to associated values. This is why a dictionaries are sometimes called associative arrays or maps. For example, we can map letters of the alphabets to numbers. There are five basic behaviours to start with, `__getitem__`, `__setitem__`, `__len__`, `__iter__` and  `__delitem__`.

Maps extends a dictionary, an abstraction where unique keys are mapped to associative values. A real-world example os this is storing country name and associating it with their currencies.Maps could be sorted or unsorted

### Details
Hash functions convert keys into indices in hash tables, supporting near O(1) average time complexity for insertions, deletions, and lookups.

Good hashing minimizes collisions, which occur when multiple keys map to the same index.

### Hash Tables

A hash table is a list of paired values. It is a practical implementation of a map data structure.
It organizes data using hash functions in order to support quick insertion, removal, search, look-up. Basic types include the hash set and the hash mal

### The Principle of Hash Table

The key idea of Hash Table is to use a hash function to map keys to buckets. To be more specific,

1. When we insert a new key, the hash function will decide which bucket the key should be assigned and the key will be stored in the corresponding bucket;
2. When we want to search for a key, the hash table will use the same hash function to find the corresponding bucket and search only in the specific bucket.

### Keys to hash table design

There are two basic keys to the design of hash tables

- Hash Functions
- Collision Resolution

### Hash Sets

The hash set is one of the implementations of a set data structure to store no repeated values.
The hash map is one of the implementations of a map data structure to store (key, value) pairs.

### Sets

Another implementation of maps. Set operations including add, remove, and lookup are highly efficient, in a constant time O(1)

A set is an unordered collection of elements, without duplicates, that typically supports efficient membership tests. Unlike maps, elements in a set do not have auxilary values, they are jusk keys.

### Examples
Storing user credentials in a hash map for fast access.

### Key Concepts
- Hash functions convert keys to indices.  
- Collision handling essential for correctness.  
- Hash tables provide fast average lookup.

### Summary
Hashing is fundamental for efficient data storage and retrieval across computer science.
