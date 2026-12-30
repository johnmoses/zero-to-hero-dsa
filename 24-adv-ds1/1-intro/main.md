# Chapter 24: Advanced Data Structures I
## Why this matters
A customer database has 2,000 records and 1,500 "same person" matches. Relabeling groups on every match takes about 2.8 million steps, and union-find takes about 21,000. A dashboard over 20,000 sensors with constant changes and range-total questions takes about 10 million additions by re-adding, and a segment tree takes about 129,000 node visits.
## Objective
Use union-find, segment trees, and Fenwick trees for connectivity and for range queries on data that changes.
## Key results
By the end of this chapter you can:
1. Rebuild `UnionFind` with path compression and union by rank, and explain what each optimization buys.
2. Rebuild a Fenwick tree's `update` and `prefix_sum` and explain the `idx & -idx` step.
3. Given a range-query problem, choose between a prefix array, a Fenwick tree, and a segment tree, and say what each can and cannot do.
4. Explain the measured gaps: about 2.8 million versus 21,000 (union-find), about 10 million versus 129,000 (segment tree), and about 5.3 million versus 21,000 (Fenwick tree).

Check yourself: run `./run_tests.sh 24-adv-ds1`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Union-Find (Disjoint Set Union)](../2-union-find) — Tier 1 · Union-Find (DSU) · measured demo
- [Segment Tree (Range Sum)](../3-segment-trees) — Tier 1 · Segment Tree · measured demo
- [Fenwick Tree (Binary Indexed Tree)](../4-fenwick-trees) — Tier 1 · Fenwick Tree / BIT · measured demo
## Reference: Introduction to Advanced Data Structures 1

### Introduction

Advanced data structures provide powerful tools to solve complex algorithmic problems efficiently. This chapter introduces key data structures beyond arrays, lists, and trees, focusing on those that support dynamic updates and queries.

### Details

The chapter covers:

- **Union-Find (Disjoint Set Union):** Efficiently manages partitioning of elements into disjoint sets for connectivity queries.
- **Segment Trees:** Enables fast range queries and updates on arrays.
- **Fenwick Trees (Binary Indexed Trees):** A space-efficient data structure for cumulative frequency tables and prefix sums.

These data structures are essential in problems involving dynamic intervals, connectivity, and aggregations.

### Examples

Applications include:

- Network connectivity and cycle detection (Union-Find).
- Range minimum or sum queries on mutable arrays (Segment Trees).
- Frequency counting and prefix sum queries (Fenwick Trees).

Understanding these structures deepens algorithmic skills and prepares for complex problem solving.

### Key Concepts

- Dynamic data handling with efficient query/update times.
- Hierarchical storage of information (trees).
- Trade-offs between time and space complexity.
- Use cases and implementation nuances.

### Summary

Mastering advanced data structures like Union-Find, Segment Trees, and Fenwick Trees equips you with efficient tools for handling dynamic data problems, laying a solid foundation for more specialized algorithms.
