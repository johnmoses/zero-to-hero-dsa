# Min and Max Heaps
`TIER: 2` · Reference

## Where you meet this
A hospital triage list always needs the most urgent patient next. A min-heap keeps the smallest value on top and a max-heap the largest, and reading the top is O(1).
**Why it matters:** A heap does not keep everything sorted. It only keeps the best item reachable.
**Next:** [Heap operations](../3-heap-operations).
## Introduction
Min heaps keep the smallest element at the root, max heaps keep the largest.

## Details
Insertion and extraction adjust the heap using sift-up or sift-down operations to maintain heap property.

Max heaps implement priority queues for largest-first access; min heaps for smallest-first access.

## Examples
Inserting elements while maintaining min heap structure.

## Key Concepts
- Heap property ensures root is min or max.  
- Array-based implementation is efficient.  
- Balancing operations maintain heap after updates.

## Summary
Min and max heaps provide structured priority access suitable for dynamic sets.
