# Constraint Satisfaction (Sudoku Solver)

`TIER: 1` · **Pattern:** DFS / Backtracking (CSP application) · **Tags:** Backtracking, Recursion
**See also:** [LeetCode 37 — Sudoku Solver](https://leetcode.com/problems/sudoku-solver/)

> Backtracking specialized to a constraint-satisfaction problem. The full pattern
> walkthrough is the canonical home at [`../5-backtracking`](../5-backtracking).

## Problem

Fill a 9×9 grid (`0` = empty) so every row, column, and 3×3 box holds 1..9 exactly
once. Solve in place; return `True` if solvable.

## When to use this pattern

Assign values to variables under rules: Sudoku, graph coloring, crossword,
scheduling. Signal words: "fill the grid so each row/col/box...", "assign subject to
constraints", "satisfy all rules".

## Key idea

Take the next empty cell, try digits 1..9, keep a digit only if it's absent from its
row, column, and box; recurse; reset on dead ends. Same choose → recurse →
un-choose skeleton as N-Queens. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
