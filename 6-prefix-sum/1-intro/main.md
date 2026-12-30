# Chapter 6: Prefix Sums and Difference Arrays
## Why this matters
A retailer applies 1,000 promotions, each covering a range of 10,000 product ids. Adding to every product in every range takes about 2.5 million increments. A difference array records two edits per promotion and needs 12,000 operations.
## Objective
Answer range questions and apply range updates with one pass of preparation instead of one pass per question.
## Key results
By the end of this chapter you can:
1. Build a prefix-sum array and answer any range sum in O(1).
2. Rebuild `range_updates` with a difference array and explain why it is the inverse of a prefix sum.
3. Rebuild `subarray_sum` (prefix sum plus a dictionary) and explain why it counts stretches that sum to K, including negative numbers.
4. Explain the measured gaps: about 2.5 million versus 12,000 for promotions, and about 4.5 million versus 3,000 for zero-sum stretches.

Check yourself: run `./run_tests.sh 6-prefix-sum`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Cumulative Sums](../2-cumulative-sums) — Reference
- [Difference Arrays](../3-difference-arrays) — Tier 1 · Prefix Sum / Difference Array · measured demo
- [Prefix Sum Applications (Subarray Sum Equals K)](../4-application-examples) — Tier 1 · Prefix Sum + Hash Map · measured demo
## Reference: Introduction to Prefix Sum

### Introduction
Prefix Sum is a technique that preprocesses an array to enable efficient range sum queries.

It is used to efficiently calculate the sum of all elements in an array up to a specified index. It is also known as cumulative sum

What it does is to  pre-compute the sum of all elements up to each index in the array and then use these pre-computed sums to quickly calculate the sum of any sub-array in the array.

### Details
It involves creating an auxiliary array where each element at index i is the sum of all elements from the start to i.

With prefix sums, you can find the sum of any subarray in constant time by subtracting prefix sums.

### Efficiency
It has time complexity of O(n) and a space complexity of O(n), it is efficient and widely used in various computational problems such as range sum queries, dynamic programming and more. A subarray sum would take O(N). A Q subarrays sum would take O(N*Q)

### Examples
Prefix sum array for [1,2,3,4] is [1,3,6,10].

Sum of elements from index 1 to 3 is prefix[3] - prefix = 10 - 1 = 9.

### Key Concepts
- Preprocessing array for quick sum queries.  
- Trade-off between preprocessing time and query efficiency.  
- Useful in many algorithmic problems.

### Summary
Prefix sum transforms range sum queries to O(1) operations after O(n) preprocessing.
