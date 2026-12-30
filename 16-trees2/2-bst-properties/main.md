# Binary Search Tree (BST) Properties
`TIER: 2` · Reference

## Where you meet this
A dictionary app keeps words in a tree where everything to the left of a node sorts before it and everything to the right sorts after it. That rule lets a lookup skip half of the tree at every step, but only if it holds everywhere, which `is_bst` verifies.
**Why it matters:** The BST rule is about whole subtrees, not just a node and its two children.
**Next:** [AVL trees](../3-avl-tree).
## Introduction
BSTs maintain ordered structure properties allowing efficient searching, insertion, and deletion.

## Details
Keys in the left subtree are less than the node’s key; keys in the right subtree are greater.

BST operations depend on tree height, with balanced trees ensuring optimal performance.

## Examples
In-order traversal of a BST produces sorted keys.

## Key Concepts
- Left subtree keys < node < right subtree keys.  
- BST supports O(log n) operations when balanced.  
- In-order traversal yields sorted data.

## Summary
BSTs provide foundational ordered data storage for efficient dynamic sets.
