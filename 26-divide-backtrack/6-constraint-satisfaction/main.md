# Constraint Satisfaction (Sudoku Solver)

`TIER: 1` · **Pattern:** DFS / Backtracking (CSP application) · **Tags:** Backtracking, Recursion

> Backtracking specialized to a constraint-satisfaction problem. The full pattern
> walkthrough is the canonical home at [`../5-backtracking`](../5-backtracking).

## A real-world problem
A timetabling tool must fill a 9 x 9 grid where every row, column, and 3 x 3 block holds the digits 1 to 9 exactly once. The puzzle starts with **51 empty cells**.
**Obvious approach:** try every possible filling of the empty cells. That is about **10^48** fillings (computed, not run), far more than any computer can check.
**Why it breaks:** a wrong digit near the start makes every filling that follows it wrong, but brute force keeps enumerating them all.
**The tool:** fill one empty cell at a time with a digit that does not clash with its row, column, or block. If no digit fits, undo the previous choice (backtrack). That solved the grid with **37,652 digit checks**.
**Same idea elsewhere:** exam and shift scheduling, map coloring, register allocation in compilers, configuration solvers with compatibility rules.
`python main.py` prints the measured numbers.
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
