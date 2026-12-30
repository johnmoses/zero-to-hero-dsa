# Chapter 15: Trees I
## Why this matters
A file manager must delete 1,000 nested folders, and a folder can only be deleted when it is empty. Deleting parents first fails 500 times. Deleting children first fails 0 times. The order of the traversal is the solution.
## Objective
Represent hierarchies as binary trees and process them with the right traversal and a recursive combine step.
## Key results
By the end of this chapter you can:
1. Write inorder, preorder, postorder, and level-order traversals, and say which one fits deleting, copying, printing a sorted tree, and visiting nearest-first.
2. Rebuild `height`, `size`, and `tree_max` from blank files and name each function's base case.
3. Explain the measured gap in `4-recursive-algorithms`: about 160,000 climbing steps versus 800 visits.
4. Explain why a very deep, skewed tree can overflow the call stack, and how to avoid it.

Check yourself: run `./run_tests.sh 15-trees1`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Binary Tree Structure](../2-binary-tree-structure) — Reference
- [Tree Traversals](../3-tree-traversals) — Tier 1 · Tree Traversal (DFS orders + BFS) · measured demo
- [Recursive Tree Algorithms](../4-recursive-algorithms) — Tier 1 · Tree Recursion (combine subtree answers) · measured demo
## Reference: Introduction to Trees

### Introduction
A tree is a hierarchical data structure consisting of nodes connected by edges, with a designated root node and child-parent relationships.

### Details
Trees are widely used to represent hierarchical data like file systems, organizational charts, and abstract syntax.

A binary tree is a specialized tree where each node has at most two children: left and right.

### Examples
Binary trees are common in searching and sorting algorithms like binary search trees and heaps.

### Key Concepts
- Node: An item stored in the tree
- Root: The topmost node that has no parent
- Child: A node immediately below and directly connected to a given node
- Parent: A node immediately above and directly connected to a given node
- Siblings: The children of a common parent
- Leaf: A node that has no children
- Interior node: A node that has at least one child
- Edge/Branch/Link: The line that connects a parent to the child
- Descendant: All the node's children down to the leaves
- Ancestor: A node's parent up to the root
- Path: The sequence of edges that connects a node with one of its descendants
- Path Length: The number of edges in a path
- Depth or Level: The length of the path connecting the root
- Height: The length of the longest path
- Subtree: A tree formed from viewpoint of a node and all its descendants

### Summary
Trees provide powerful models for hierarchical data and underpin many algorithms.
