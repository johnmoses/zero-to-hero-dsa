# Tree Traversals

`TIER: 1` · **Pattern:** Tree Traversal (DFS orders + BFS) · **Tags:** Tree, DFS, BFS
**See also:** [LeetCode 94 — Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/)

## Problem

Visit every node in in-order, pre-order, post-order, and level order.

```
tree 1(2(4,5),3)  ->  in [4,2,5,1,3]  pre [1,2,4,5,3]  post [4,5,2,3,1]  level [1,2,3,4,5]
```

## When to use this pattern

Almost every tree problem starts here. Signal words: "in-order → sorted BST", "by
levels → BFS", "children before parent → post-order".

## Key idea

The three DFS orders differ only in **when** you record the node relative to its two
recursive calls. Level order uses a queue instead of recursion. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
