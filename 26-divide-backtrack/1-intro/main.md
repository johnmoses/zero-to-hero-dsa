# Chapter 26: Divide and Conquer, and Backtracking
## Why this matters
Sorting 2,000 orders by selection takes about 2 million comparisons, and merge sort takes about 19,000. The median of 50,000 latencies costs about 715,000 comparisons by sorting and about 142,000 by quickselect. Placing 9 queens by testing all 362,880 arrangements takes about 8,400 placements with backtracking.
## Objective
Split a problem in halves, or prune a search tree as soon as a branch cannot succeed.
## Key results
By the end of this chapter you can:
1. Rebuild `merge_sort` and `quickselect` from blank files, and state what each recursion keeps and what it discards.
2. Write down the choose, explore, and un-choose steps of backtracking and rebuild `solve_n_queens`.
3. Explain why pruning matters with the measured numbers: 362,880 arrangements versus about 8,400 placements, and about 10^48 Sudoku fillings versus about 37,700 digit checks.
4. Decide, for a new problem, whether the answer comes from combining halves (divide and conquer) or from searching choices (backtracking).

Check yourself: run `./run_tests.sh 26-divide-backtrack`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Divide & Conquer (Merge Sort)](../2-divide-and-conquer) — Tier 1 · Divide & Conquer (canonical home) · measured demo
- [Classic D&C (Quickselect — kth smallest)](../4-classic-problems) — Tier 1 · Divide & Conquer (prune one side) · measured demo
- [Backtracking (N-Queens)](../5-backtracking) — Tier 1 · DFS / Backtracking (canonical home) · measured demo
- [Constraint Satisfaction (Sudoku Solver)](../6-constraint-satisfaction) — Tier 1 · DFS / Backtracking (CSP application) · measured demo
## Reference: Introduction to Divide and Conquer and Backtracking

### Introduction

This chapter introduces two fundamental algorithmic paradigms: Divide and Conquer and Backtracking. Both are powerful techniques used to solve complex problems by breaking them down into simpler subproblems or exploring solution spaces systematically.

### Details

- **Divide and Conquer** splits a problem into smaller independent subproblems, solves each recursively, and combines their results. This paradigm underlies many efficient algorithms like mergesort and quicksort.
  
- **Backtracking** explores all potential solutions by constructing candidates incrementally and abandoning partial candidates that cannot lead to a valid solution (pruning). It is often used for constraint satisfaction problems.

The chapter covers theoretical foundations, common problem patterns, and classic examples illustrating these approaches.

### Examples

- Divide and Conquer: Merge Sort, Binary Search.
- Backtracking: N-Queens, Sudoku Solver, Subset Sum.

### Key Concepts

- Problem decomposition and recursive strategies.
- Pruning search space to improve efficiency.
- Master theorem for analyzing recursive algorithm complexity.
- Handling constraints systematically in search.

### Summary

Understanding Divide and Conquer alongside Backtracking equips you with versatile techniques for algorithm design—enabling efficient solutions to sorting, searching, combinatorial, and constraint-based problems.
