# Chapter 8: Linked Lists I
## Why this matters
A job scheduler chains 100,000 tasks in a linked list. A bad config makes the last task point back to the middle, so the scheduler would run forever. Remembering every visited task stores 100,000 entries. Two pointers that move at different speeds need 2.
## Objective
Build, traverse, and reverse singly linked lists, and use pointer speed to answer structural questions in one pass.
## Key results
By the end of this chapter you can:
1. Insert and delete at the head, the tail, and the middle of a singly linked list, and state the cost of each.
2. Rebuild `find_middle` and `has_cycle` from a blank file.
3. Explain the measured gap in `3-fast-and-slow-pointers`: 100,000 remembered tasks versus 2 pointers.
4. Reverse a list in place with `reverse_list` and trace the three pointers (`prev`, `curr`, `nxt`) on a four-node list.

Check yourself: run `./run_tests.sh 8-linked-lists1`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Singly Linked List Structure](../2-singly-linked-list) — Reference
- [Fast & Slow Pointers](../3-fast-and-slow-pointers) — Tier 1 · Fast & Slow Pointers (canonical home) · measured demo
- [4 Linked List Problems](../4-linked-list-problems) — Reference
## Reference: Introduction to Linked Lists

### Introduction
Linked Lists are linear data structures consisting of nodes, where each node contains data and a reference to the next node. It is an alternative data structure to array-based sequences.

### Details
Unlike arrays, linked lists allow dynamic memory allocation and efficient insertion/deletion without shifting elements.

Types of linked lists include singly linked, doubly linked, and circular linked lists. Understanding linked lists is foundational for complex data structures and algorithms.

### Examples
A singly linked list node contains:

- Data value  
- Reference to the next node

### Key Concepts
- Dynamic size and efficient insertions/deletions.  
- Nodes connected by pointers or references.  
- Different types provide different capabilities.

### Summary
Linked lists offer flexible storage compared to arrays and form the basis for many advanced structures.
