# Queue Operations
`TIER: 2` · Reference

## Where you meet this
A print server handles jobs in the order they arrive. A queue is first in, first out: the oldest job leaves first.
**Why it matters:** A queue gives you the oldest item in constant time, if it is built well (see the array and linked-list versions).
**Next:** [Expression evaluation](../4-expression-evaluation).
## Introduction
Queues support operations including enqueue, dequeue, front (peek), and isEmpty.

## Details
- **Enqueue:** Add element at the rear.  
- **Dequeue:** Remove element from the front.  
- **Front/Peek:** Access the front element without removing.  
- **isEmpty:** Check if queue is empty.

Used in task scheduling, buffering, and breadth-first search.

## Examples
Simulate a printer queue managing jobs in order.

## Key Concepts
- FIFO principle dictates queue behavior.  
- Operations run in constant time.  
- Implementable via arrays, linked lists, or deque.

## Summary
Queues provide orderly processing with first-in-first-out behavior essential in many algorithms.
