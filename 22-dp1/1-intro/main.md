# Chapter 22: Dynamic Programming I
## Why this matters
A flooring company counts the ways to tile a 2 x 30 strip. Plain recursion makes about 1.7 million calls, and a table makes 30 steps. A diff tool comparing two 11-line files makes about 537,000 recursive calls where a table needs 144 cells.
## Objective
Turn an exponential recursion into a polynomial table by spotting overlapping subproblems.
## Key results
By the end of this chapter you can:
1. For a new problem, write down the state, the transition, and the base case before writing any code.
2. Write memoized (`2-memoization`) and tabulated (`3-tabulation`) versions of the same recurrence, and say how they differ.
3. Rebuild `climb_stairs` and `lcs` from blank files.
4. Explain the measured gaps: about 1.7 million calls versus 30 steps, and about 537,000 calls versus 144 cells.

Check yourself: run `./run_tests.sh 22-dp1`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Memoization](../2-memoization) — Reference
- [Tabulation](../3-tabulation) — Reference
- [1D DP Patterns](../4-1d-dp-patterns) — Tier 1 · 1D Dynamic Programming · measured demo
- [2D DP Patterns](../5-2d-dp-patterns) — Tier 1 · 2D Dynamic Programming · measured demo
## Reference: Introduction to Dynamic Programming

### Introduction

Dynamic Programming (DP) is a method for solving complex problems by breaking them down into simpler subproblems. It is widely used in algorithm design to optimize recursive solutions by storing the solutions to subproblems to avoid redundant computations.

### Details

DP is applicable when a problem exhibits two key properties:

- **Overlapping Subproblems:** The problem can be broken down into subproblems which are reused multiple times.
- **Optimal Substructure:** The solution to a problem can be constructed efficiently from solutions to its subproblems.

There are two main approaches to DP:

- **Top-Down (Memoization):** Recursion with caching of computed results.
- **Bottom-Up (Tabulation):** Iterative computation and building a table.

DP is commonly used to solve optimization problems, such as finding the shortest path, computing the longest subsequence, and counting combinations.

### Examples

Some classic examples of problems solved using DP:

- Fibonacci sequence calculation.
- Coin change problem.
- Longest Common Subsequence.
- 0/1 Knapsack problem.

These problems show how naive recursive approaches can be improved to run efficiently using DP techniques.

### Key Concepts

- **Memoization:** Caching results of recursive function calls.
- **Tabulation:** Solving problems iteratively by filling a DP table.
- **State and Transition:** Defining the parameters that represent the problem state and how states relate.
- **Time and Space Complexity:** DP often reduces exponential time to polynomial time but may require additional memory.

### Summary

Dynamic Programming is a systematic way to solve problems involving overlapping subproblems and optimal substructure by storing intermediate results. This introduction lays the foundation for learning memoization, tabulation, and common DP problem patterns.
