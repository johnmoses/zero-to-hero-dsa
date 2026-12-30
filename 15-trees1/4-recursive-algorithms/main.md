# Recursive Tree Algorithms

`TIER: 1` · **Pattern:** Tree Recursion (combine subtree answers) · **Tags:** Tree, Recursion

## A real-world problem
A comment thread has **800 comments**, with replies nested **400 levels** deep. How deep is the thread, how many comments are there, and which has the most upvotes?
**Obvious approach:** from every comment, climb back up to the top to measure its depth. That is **160,000 climbing steps**.
**Why it breaks:** every climb repeats the path that the climb before it already took.
**The tool:** let each comment ask its replies and combine the answers: height is 1 plus the larger child height, size is 1 plus both child sizes, the maximum is the larger of itself and its children. Each comment is visited once, **800 visits**.
**Same idea elsewhere:** folder sizes, the depth of a JSON document, the total cost of a bill of materials, the heaviest branch of a category tree.
`python main.py` prints the measured numbers.
## Problem

Compute tree quantities recursively: height, size (node count), and max value.

```
tree 1(2(4),3)  ->  height 3, size 4, max 4
```

## When to use this pattern

Height/depth, counts, sums, "is balanced", diameter, min/max — any value defined in
terms of subtrees. Signal: the answer for a tree is a simple function of its two
subtrees' answers.

## Key idea

One skeleton: base case on `None`, recurse left and right, then combine. Only the
combine step changes between problems. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
