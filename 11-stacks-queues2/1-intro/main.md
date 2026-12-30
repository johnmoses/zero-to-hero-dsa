# Chapter 11: Stacks and Queues II: Monotonic Structures
## Why this matters
A stock fell almost every day for 5,000 days. For each day, when is the next higher price? Scanning forward from every day takes about 12.5 million comparisons, and a stack of waiting days does it in at most 10,000 operations. A dashboard showing the worst latency of the last 60 seconds needs the same idea with a deque.
## Objective
Use monotonic stacks and deques to answer next-greater and window-extreme questions in one pass.
## Key results
By the end of this chapter you can:
1. Rebuild `next_greater_elements` and `max_sliding_window` from blank files.
2. Explain why every element is pushed and popped at most once, so the whole pass is O(n) even with a loop inside the loop.
3. Recognize the signal words ("next greater", "previous smaller", "max of every window of size k") in a problem you have not seen.
4. Apply the idea to `largest_rectangle_area` in `5-problem-applications`.

Check yourself: run `./run_tests.sh 11-stacks-queues2`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Monotonic Stack](../2-monotonic-stacks) — Tier 1 · Monotonic Stack (canonical home) · measured demo
- [Monotonic Deque](../3-monotonic-queues) — Tier 1 · Monotonic Deque · measured demo
- [Deque (Double-Ended Queue)](../4-deque) — Reference
- [Problem Applications of Advanced Stacks and Queues](../5-problem-applications) — Reference
## Reference: Introduction to Advanced Stacks and Queues

### Introduction
This chapter covers advanced data structures like monotonic stacks, monotonic queues, and deques, along with practical problem applications.

### Details
- **Monotonic stacks/queues:** Maintain elements in sorted order to solve range and interval problems efficiently.
- **Deque (double-ended queue):** Allows insertion/removal from both ends.
- These structures extend capabilities beyond basic stacks and queues.

### Examples
Monotonic stack used for computing next greater elements efficiently.

### Key Concepts
- Specialized stacks/queues for optimized queries.  
- Useful in sliding window maximum/minimum problems.  
- Deques provide flexible double-ended operations.

### Summary
Advanced stacks and queues enable more efficient algorithms for complex real-world problems.
