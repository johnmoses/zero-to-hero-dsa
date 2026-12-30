# Chapter 5: Two Pointers and Sliding Windows
## Why this matters
A monitoring system stores CPU load once a minute for 100,000 minutes. Which 60-minute stretch was the busiest? Re-adding 60 readings for every start minute takes about 6 million additions. A window that adds one reading and drops one takes at most 200,000.
## Objective
Replace nested loops over arrays and strings with pointers that only move forward.
## Key results
By the end of this chapter you can:
1. From the signal words in a problem, choose between opposite-end two pointers, a fixed window, and a variable window (use the signal table in `PATTERNS.md`).
2. Rebuild `two_sum_sorted`, `max_sum_subarray`, and `min_subarray_len` from blank files.
3. Explain each measured gap in the topics' real-world problems: about 4.5 million pair checks versus at most 3,000 steps, about 6 million versus at most 200,000, and about 4.5 million versus at most 10,000.
4. Say why the variable window needs positive numbers, and give an input with negatives where it gives a wrong answer.

Check yourself: run `./run_tests.sh 5-two-pointers`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Two Pointers (opposite ends)](../2-two-pointers-technique) — Tier 1 · Two Pointers — opposite ends · measured demo
- [Fixed-Size Sliding Window](../3-fixed-size-sliding-window) — Tier 1 · Sliding Window — fixed size · measured demo
- [Variable-Size Sliding Window](../4-variable-size-sliding-window) — Tier 1 · Sliding Window — variable size · measured demo
## Reference: Introduction to Two Pointers

### Introduction
The two pointers technique uses two indices to traverse a data structure, often an array or string, to solve problems efficiently.

### Variants

- Left & Right Pointer (Approaching from both ends of Array)

- Slow & Fast Pointers: Using two pointers with different speed of movement. Typically they starts from the left end, then the first pointer advances fast and give some feedback to the slow pointer and do some calculation

### Details
Two pointers can move at different speeds or directions to find subarrays, pairs, or partitions. This technique reduces the need for nested loops, improving time complexity.

Applications include searching pairs with a sum, reversing arrays, and detecting cycles in linked lists.

### Examples
Using two pointers on a sorted array to find pairs summing to a target.

Example:
Input: nums = [1, 2, 3, 4, 6], target = 6
Output: [1, 3]

Explanation:
Initialize two pointers, one at the start (left) and one at the end (right) of the array.
Check the sum of the elements at the two pointers.
If the sum equals the target, return the indices.
If the sum is less than the target, move the left pointer to the right.
If the sum is greater than the target, move the right pointer to the left.

### Key Concepts
- Employs two indices traversing the data structure.  
- Can move pointers towards each other or at different strides.  
- Improves efficiency by reducing time complexity.

### Summary
The two pointers technique is a powerful and versatile method for solving array and string problems efficiently.
