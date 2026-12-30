# Chapter 2: Complexity Analysis
## Why this matters
Checking 1,000,000 sorted order ids one by one reads up to 1,000,000 entries. Binary search reads about 40. Both are correct. Complexity analysis is the vocabulary for that difference, and it lets you predict cost before you run anything.
## Objective
Describe how a piece of code scales with its input, and compare two approaches without running them.
## Key results
By the end of this chapter you can:
1. For any loop structure, state the time and space complexity in Big-O with a one-sentence reason.
2. Order the seven growth rates in `2-big-o-basics` from cheapest to most expensive, and name one real operation for each.
3. State the best, worst, and average case of `linear_search` (`4-best-worst-average-cases`) and what input produces each.
4. Predict how much longer O(n), O(n log n), and O(n^2) take when the input doubles, then confirm by counting steps.
## Path through the chapter
- [Big O Basics](../2-big-o-basics) — Reference
- [Time and Space Complexity](../3-time-and-space-complexity) — Reference
- [Best, Worst, and Average Case Complexity](../4-best-worst-average-cases) — Reference
## Reference: Introduction to Complexity

### Introduction
Complexity analysis helps us understand how an algorithm performs as the input grows. It’s essential for writing efficient programs.

### Details
Complexity generally refers to time complexity (how run time grows) and space complexity (memory use growth). Algorithms should aim for lower complexity for scalability and speed.

We analyze complexity using Big O notation focusing mainly on worst-case scenarios to ensure reliability.

### Examples
Consider a simple search through a list: checking each item one by one leads to a linear time complexity O(n).

### Key Concepts
- Complexity measures resource usage of algorithms.  
- Time and space complexities matter most.  
- Worst-case analysis ensures performance bounds.

### Summary
Complexity analysis guides developers in algorithm design and optimization by measuring efficiency.
