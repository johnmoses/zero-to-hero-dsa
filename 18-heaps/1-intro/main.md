# Chapter 18: Heaps and Priority Queues
## Why this matters
A service handled 50,000 requests this hour, and the dashboard shows the 10 slowest. Sorting everything takes about 715,000 comparisons. A heap that holds only the best 10 takes about 50,000.
## Objective
Keep the best k items of a stream and schedule work by priority.
## Key results
By the end of this chapter you can:
1. Rebuild `heapify`, `insert`, and `extract_max` and state why each is O(log n) (`3-heap-operations`).
2. Rebuild `find_top_k_elements` and explain why you use a min-heap to keep the k largest.
3. Use a priority queue to schedule tasks by priority (`4-priority-queue-applications`).
4. State when a size-k heap beats a full sort, and when it does not.

Check yourself: run `./run_tests.sh 18-heaps`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Min and Max Heaps](../2-min-max-heap) — Reference
- [Heap Operations](../3-heap-operations) — Reference
- [Priority Queue Applications](../4-priority-queue-applications) — Reference
- [Top-K Elements](../5-top-k-problems) — Tier 1 · Heap / Top-K · measured demo
## Reference: Introduction to Heaps

### Introduction
Heaps are specialized tree-based data structures satisfying the heap property: in a max heap, parent nodes are greater than or equal to their children; in a min heap, less than or equal.

### Details
Heaps are commonly implemented as binary heaps using arrays for efficient access.

They support priority queue operations where the highest (or lowest) priority element is accessible in constant time.

### Examples
Min heap stores the smallest element at the root, facilitating efficient extraction.

### Key Concepts
- Binary heap uses array-based representation.  
- Efficient insert and extract operations.  
- Useful for priority queues and heap sort.

### Summary
Heaps optimize access to highest or lowest elements efficiently in dynamic data sets.
