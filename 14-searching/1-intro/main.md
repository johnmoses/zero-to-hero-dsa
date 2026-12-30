# Chapter 14: Searching
## Why this matters
An orders table holds 1,000,000 sorted ids. Scanning for one that is missing reads all 1,000,000 entries, and binary search reads 40. The same idea finds the first bad commit in 1,000 with at most 10 test runs, and the slowest processing speed that meets a deadline in 12 checks instead of 1,716.
## Objective
Search data in the cheapest way its structure allows, and recognize when the thing you are searching is an answer and not an array.
## Key results
By the end of this chapter you can:
1. Rebuild `binary_search` and `search_rotated` from blank files.
2. Rebuild `min_eating_speed` and explain what "monotone feasibility" means and why it makes binary search valid.
3. Explain the measured gaps: 1,000,000 reads versus 40, and 1,716 tries versus 12.
4. For sorted uniform data, an unbounded sorted stream, and a unimodal function, pick interpolation, exponential, or ternary search and justify it (topics 6, 7, 8).

Check yourself: run `./run_tests.sh 14-searching`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Linear Search](../2-linear-search) — Reference
- [Binary Search on Index](../3-binary-search) — Tier 1 · Binary Search on Index · measured demo
- [Search in Rotated Sorted Array](../4-search-in-rotated-arrays) — Tier 1 · Binary Search (variant) · measured demo
- [Interpolation search](../6-interpolation-search) — Reference (code only)
- [Exponential search](../7-exponential-search) — Reference (code only)
- [Ternary search](../8-ternary-search) — Reference (code only)
- [Meta search](../10-meta-search) — Reference (code only)
- [Binary Search on the Answer](../11-search-problems) — Tier 1 · Binary Search on the Answer · measured demo
## Reference: Introduction to Searching

### Introduction
Searching algorithms locate specific elements within data structures. Efficient searching is fundamental in computer science. They are designed to navigate or run through data structures to find the desired data. Search algorithms are very important in databases, web search engines, and more.

### Details
Two main types of searching:

- **Linear Search:** Checks each element sequentially until found or exhausted.  
- **Binary Search:** Divides sorted data repeatedly to reduce search space.

Some of the other search algorithms are as follows:

1. Jump search
2. Interpolation Search
3. Exponential Search
4. Ternary Search
5. Fibonacci Search
6. Meta Search

### Linear Search

This is the simplest. It is also called sequential search. It works by iteratively checking each element of the list until the target element is found or the end of the list is reached.

### Binary Search

Binary search is a highly efficient searching algorithm used for finding the position of a target value within a sorted array. It reduces the number of comparisons and thus the time complexity

### Jump Search

Jump search is an algorithm for searching in a sorted array. The basic idea is to jump ahead by fixed steps and then perform a linear search within the identified block where the target element might be located.

### Interpolation Search

Interpolation search is an algorithm for searching for a specific value in a sorted array. It is an improvement over binary search for uniformly distributed datasets. The basic idea of interpolation search is to estimate the position of the target value based on the values at the ends of the current search interval, thus potentially reducing the number of comparisons needed.

### Exponential Search

Exponential search is an algorithm designed for searching in a sorted array. It is particularly efficient for unbounded or infinite lists and combines binary search with an exponential growth step to find the range where the target value might exist. It is useful when the size of the list is unknown or when we want to find an element in a large sorted list efficiently.

### Ternary Search

Ternary search is an algorithm designed for searching in sorted arrays, similar to binary search. However, instead of dividing the search space in half, ternary search divides it into three parts. It is particularly efficient for finding the maximum or minimum value of a unimodal function, but it can also be used for general searching.

### Fibonacci Search

Fibonacci search is an algorithm for searching for a specific value in a sorted array. It is a modification of binary search that uses Fibonacci numbers to define the search intervals. Fibonacci search is particularly useful when the size of the array is not known in advance or when the distribution of values is uneven.

### Sentinel Linear Search

Sentinel linear search is a variation of the linear search algorithm that aims to optimize the search process by reducing the number of comparisons needed to find the target element. It achieves this optimization by eliminating the need for a conditional check within the loop for the target element.

### Meta Search

Meta search is a technique used in information retrieval and web searching that involves querying multiple search engines or databases simultaneously and combining the results into a single, unified list. This approach allows users to access a broader range of information sources and potentially obtain more comprehensive and relevant results compared to using a single search engine.
Referrences

Searching algorithms vary in approach and efficiency depending on data organization.

### Examples
Use linear search for unsorted data; binary search for sorted arrays.

### Key Concepts
- Linear search has O(n) time complexity.  
- Binary search achieves O(log n) on sorted data.  
- Data properties dictate search algorithm choice.

### Summary
Understanding searching types sets the foundation for efficient data retrieval and algorithm design.
