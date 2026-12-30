# Chapter 25: Advanced Data Structures II
## Why this matters
A conference has 2,000 sessions. Counting, for every start, how many sessions are running takes 4 million checks, and a sweep over sorted start and end events takes about 52,000 steps. Merging 1,500 calendar meetings takes about 1 million pair checks by repeated joining, and sorting first takes about 18,000 steps.
## Objective
Use bit tricks, interval merging, sweep lines, and monotonic stacks on interval and event problems.
## Key results
By the end of this chapter you can:
1. Rebuild `merge_intervals` and `max_overlaps` from blank files.
2. Explain why sorting first is what makes interval problems simple.
3. Explain `n &= n - 1` and use it for `count_set_bits`.
4. Run `kmp_search` from `3-advanced-string-algorithms` and say what the `compute_lps` array stores.

Check yourself: run `./run_tests.sh 25-adv-ds2`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Bit Manipulation (Count Set Bits)](../2-bit-manipulation) — Tier 1 · Bit Manipulation · measured demo
- [Advanced String Algorithms](../3-advanced-string-algorithms) — Reference
- [Interval Algorithms (Merge Intervals)](../4-interval-algorithms) — Tier 1 · Sort-then-sweep intervals · measured demo
- [Sweep Line (Max Overlapping Intervals)](../5-sweep-line-algorithms) — Tier 1 · Sweep Line · measured demo
- [Monotonic Stack Applications (Daily Temperatures)](../6-monotonic-stack-applications) — Tier 1 · Monotonic Stack (application) · measured demo
## Reference: Introduction to Advanced Data Structures 2

### Introduction

This chapter covers additional advanced data structures and algorithmic techniques that expand on previous topics to solve more complex problems efficiently, including bit manipulation, advanced string algorithms, interval methods, and specialized stack techniques.

### Details

Topics covered include:

- Bit Manipulation: Efficient operations on bits to solve problems quickly.
- Advanced String Algorithms: Algorithms such as KMP, Z-algorithm, suffix arrays for pattern matching and string processing.
- Interval Algorithms: Techniques for handling and optimizing interval-based problems.
- Sweep Line Algorithms: A powerful paradigm for processing events or geometric problems sorted by one dimension.
- Monotonic Stack Applications: Specialized stack techniques for particular problem patterns.

These tools are widely used in competitive programming and real-world scenarios for efficient problem solving.

### Examples

Applications include:

- Counting subarrays with certain properties using bitwise operations.
- String matching in text processing.
- Scheduling and merging intervals.
- Geometry and event management via sweep lines.
- Problems involving nearest smaller or larger elements with monotonic stacks.

### Key Concepts

- Leveraging bitwise operations for performance.
- Preprocessing strings for efficient matching.
- Geometrical and temporal event handling.
- Stack-based optimization for order-related queries.

### Summary

Mastering these advanced data structures and algorithms unlocks powerful techniques to handle a wide variety of complex computational problems with efficiency and elegance.
