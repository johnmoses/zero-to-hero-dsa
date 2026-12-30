# Tree Traversals

`TIER: 1` · **Pattern:** Tree Traversal (DFS orders + BFS) · **Tags:** Tree, DFS, BFS

## A real-world problem
A file manager must delete a tree of **1,000 folders**. A folder can only be deleted once it is empty.
**Obvious approach:** delete each folder as soon as you reach it (preorder, parent first). **500 deletes fail** because the folder still has contents, and the job never finishes without retries.
**Why it breaks:** the order of the visit matters, not just that every folder is visited. A parent comes before its children in this order, which is the opposite of what the task needs.
**The tool:** postorder visits both subtrees before the folder itself, so every folder is empty by the time it is deleted. That is **0 failures**. Use inorder for sorted output from a binary search tree, and level order for 'nearest first'.
**Same idea elsewhere:** evaluating an expression tree (children before operators), copying a directory (parents first), printing an org chart level by level.
`python main.py` prints the measured numbers.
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
