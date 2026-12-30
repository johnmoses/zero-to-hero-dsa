# Chapter 23: Dynamic Programming II
## Why this matters
A catalog needs the closest existing title for a new listing. Edit distance by plain recursion takes about 570,000 calls for two 14-character titles, and a table takes 225 cells. Comparing two 2,000-line files needs about 4 million table cells, or 4,002 with two rolling rows.
## Objective
Solve string DP problems, and shrink DP memory when each row depends only on the previous one.
## Key results
By the end of this chapter you can:
1. Rebuild `edit_distance` from a blank file and explain its three transitions (delete, insert, replace).
2. Run `longest_palindromic_subseq` from `1-intro` and explain its recurrence.
3. Turn a full-table DP into a two-row DP, and say when this is allowed.
4. Explain the measured gaps: about 570,000 calls versus 225 cells, and about 4 million cells versus 4,002.

Check yourself: run `./run_tests.sh 23-dp2`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [String DP (Edit Distance)](../2-string-dp) — Tier 1 · 2D DP over two strings · measured demo
- [DP Optimization (rolling variables)](../3-dp-optimization) — Tier 1 · Space-optimized DP · measured demo
## Reference: Introduction to Advanced Dynamic Programming

### Introduction

This chapter builds on basic dynamic programming concepts, focusing on advanced topics such as string-related DP problems and optimization techniques that improve efficiency and scalability.

### Details

Advanced dynamic programming often involves applying DP to more complex problem domains such as strings, sequences, and challenging optimization problems. It also includes techniques to optimize DP computations, reducing time or space complexity.

Topics include:

- String DP: Handling problems involving strings using DP.
- DP Optimization: Strategies to improve the performance of DP algorithms like space optimization, and other mathematical optimizations.

Understanding these advanced techniques expands your ability to solve a wider array of algorithmic challenges efficiently.

### Examples

- Longest Palindromic Subsequence.
- Edit Distance variations.
- Space-optimized knapsack solutions.

Longest Palindromic Subsequence:

Given a string s, find the longest palindromic subsequence's length in s.
You may assume that the maximum length of s is 1000.

Example 1:
Input: "bbbab"
Output: 4
One possible longest palindromic subsequence is "bbbb".
Example 2:
Input: "cbbd"
Output: 2
One possible longest palindromic subsequence is "bb".


These examples demonstrate the application of DP in complex problem statements and how optimization can be critical for performance.

### Key Concepts

- Expanding DP to strings and complex data structures.
- Importance of optimization for practical algorithm design.
- Balancing time and space trade-offs.
- Recognizing patterns that enable optimization.

### Summary

Advanced dynamic programming extends foundational knowledge to tackle more challenging problems, especially those involving strings and requiring optimization. This sets the stage for more efficient and versatile DP solutions.
