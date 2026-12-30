# Circular Linked Lists
`TIER: 2` · Reference

## Where you meet this
A round-robin scheduler gives each job a turn and then starts over. A circular list has no end: the last node points back to the first.
**Why it matters:** Traversal needs a different stopping rule, because `node is None` never happens.
**Next:** [Cycle detection](../4-cycle-detection).
## Introduction
Circular linked lists are linked lists where the last node points back to the first node, forming a circle.

## Details
They can be singly or doubly linked. Circular lists allow continuous traversal starting at any node.

Use cases include buffering and round-robin scheduling.

## Examples
In a circular singly linked list, traversal stops when the pointer returns to the start node.

## Key Concepts
- Last node links to first node.  
- Supports infinite looping through nodes.  
- Useful in cyclic operations.

## Summary
Circular linked lists provide natural cyclic data structure useful in many algorithms.
