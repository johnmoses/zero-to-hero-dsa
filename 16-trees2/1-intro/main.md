# Chapter 16: Trees II: Balanced Search Trees
## Why this matters
A binary search tree that receives its keys in sorted order degenerates into a linked list, so every lookup costs O(n). Databases and language libraries use balanced trees so a lookup stays O(log n) after millions of inserts.
## Objective
Explain why balance matters, and keep a search tree balanced with rotations.
## Key results
By the end of this chapter you can:
1. State the binary search tree invariant and write `is_bst` to check it.
2. Insert the keys 1 to 1,000 in order into a plain BST, measure its height, and compare it with log2(1000).
3. Perform a left and a right rotation on paper and in code, and show that the in-order sequence does not change.
4. State an AVL tree's balance factor and name the four cases that need a rotation (`3-avl-tree`).
## Path through the chapter
- [Binary Search Tree (BST) Properties](../2-bst-properties) — Reference
- [AVL Trees](../3-avl-tree) — Reference
- [Balancing and Rotations in Trees](../5-balancing-and-rotations) — Reference
## Reference: Introduction to Advanced Trees

### Introduction
This chapter covers binary search trees (BSTs), balanced trees like AVL and Red-Black trees, and operations to maintain tree balance and efficiency.

### Details
Binary search trees are specialized tree data structures that organize elements in a way that enables fast searching, insertion, and deletion operations. This means that for any node in the tree:

- All elements in its left subtree have values less than the node's value
- All elements in its right subtree have values greater than the node's value

Balanced trees implement specific mechanisms to maintain balance and guarantee O(log n) height, improving worst-case performance.

Tree rotations help maintain balanced tree structures.

### Examples
AVL trees automatically balance after insertions to guarantee height constraints.

### Key Concepts
- BST property: left < root < right.  
- Balancing ensures efficient operations.  
- Tree rotations restructure nodes without losing BST properties.

### Summary
Advanced trees optimize search and update times by maintaining balanced hierarchical structures.
