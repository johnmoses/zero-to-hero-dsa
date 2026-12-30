# Time and Space Complexity
`TIER: 2` · Reference

## Where you meet this
A function that sums a list uses a few variables. A function that copies the list needs memory in proportion to the list. On a server or a phone with a memory limit, the second cost can matter as much as the running time. `sum_list` and `copy_list` show the two side by side.
**Why it matters:** Many speed-ups buy time with memory, so you need to count both.
**Next:** [Best, worst, and average cases](../4-best-worst-average-cases).
## Introduction
Time complexity measures the duration an algorithm takes to run, while space complexity measures the memory it needs.

## Details
Analyzing both aspects helps balance speed and resource usage. Some algorithms may be faster but consume more memory, and vice versa.

It's important to know how your program behaves in different scenarios to optimize accordingly.

## Examples
A sorting algorithm may require O(n log n) time and O(n) space.

## Key Concepts
- Time complexity describes execution time growth.  
- Space complexity describes memory usage growth.  
- Trade-offs often exist between time and space.

## Summary
Understanding both complexities enables creating balanced and efficient solutions.
