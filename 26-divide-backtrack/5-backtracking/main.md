# Backtracking (N-Queens)

`TIER: 1` · **Pattern:** DFS / Backtracking (canonical home) · **Tags:** Backtracking, Recursion

## A real-world problem
**9 tasks** must each take one of 9 time slots with constraints that mirror N-Queens: no two tasks may clash by slot or on either diagonal of the schedule grid. There are **352** valid schedules.
**Obvious approach:** build every full arrangement (every ordering of the slots) and test it. That is **362,880 arrangements**, and it multiplies by about 9 for each extra task.
**Why it breaks:** most arrangements break a constraint within their first two or three placements, but the check only happens after all 9 are placed.
**The tool:** place one task at a time and stop the moment a placement clashes (prune), undo it, and try the next. That visits only **8,393 partial placements**.
**Same idea elsewhere:** Sudoku and crossword solvers, timetabling, route planning with constraints, generating permutations and subsets with rules.
`python main.py` prints the measured numbers.
## Problem

Count the ways to place `N` queens on an `N×N` board so none attack another (no
shared row, column, or diagonal).

```
n = 1 -> 1    n = 4 -> 2    n = 8 -> 92
```

## When to use this pattern

Enumerate/count all valid configurations, or find one. Signal words: "all
permutations/combinations/subsets", "place N things so that...", "generate every
valid...".

## Key idea

Place one queen per row; try each safe column; mark, recurse, then **un-mark** before
the next try. The choose → recurse → un-choose skeleton explores every arrangement
while pruning attacked branches. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
