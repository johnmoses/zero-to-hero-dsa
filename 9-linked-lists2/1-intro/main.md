# Chapter 9: Linked Lists II
## Why this matters
A music app holds a 100,000-song queue. Reversing it by copying allocates 100,000 new nodes, and flipping each node's links in place allocates none. A corrupted free-list that loops can burn a million steps without a verdict, while Floyd's two pointers decide in about 4,000 reads.
## Objective
Manipulate doubly linked and circular lists safely, and detect corruption without extra memory.
## Key results
By the end of this chapter you can:
1. Insert and delete in a doubly linked list, updating all four links, and handle the empty-list, head, and tail cases.
2. Rebuild the in-place `reverse` for a doubly linked list and show that reversing twice restores the list.
3. Rebuild `detect_cycle` and explain why the fast pointer must meet the slow pointer inside a loop.
4. State the termination condition for traversing a circular list, and what goes wrong if you use `while node:`.

Check yourself: run `./run_tests.sh 9-linked-lists2`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Doubly Linked Lists](../2-doubly-linked-lists) — Reference
- [Circular Linked Lists](../3-circular-linked-lists) — Reference
- [Cycle Detection (Floyd's)](../4-cycle-detection) — Tier 1 · Fast & Slow Pointers (application) · measured demo
- [Complex Linked List Manipulations (Reverse a Doubly Linked List)](../5-complex-manipulations) — Tier 1 · In-place pointer rewiring · measured demo
## Reference: Introduction to Advanced Linked Lists

### Introduction
This chapter introduces advanced variations of linked lists beyond the singly linked list, including doubly and circular linked lists.

### Details
Doubly linked lists add backward links, enabling bidirectional traversal. Circular linked lists connect the last node back to the first, forming a loop.

These structures support more complex operations and are useful in various applications like navigation and resource management.

### Examples
Doubly linked list node includes pointers to previous and next nodes.

### Key Concepts
- Doubly linked list supports forward and backward traversal.  
- Circular linked lists form a closed loop.  
- Enhanced flexibility compared to singly linked lists.

### Summary
Advanced linked list types expand your toolkit for building efficient data structures.
