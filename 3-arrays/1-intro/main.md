# Chapter 3: Arrays
## Why this matters
A trading desk stores 3,000 daily profit-and-loss values in an array. Reading day 1,500 is instant. But asking "which stretch of days made the most money?" by adding up every possible stretch takes about 4.5 million additions. One running value answers it in 3,000 steps.
## Objective
Use arrays confidently (index, traverse, modify in place) and recognize when one pass with a running value replaces nested loops.
## Key results
By the end of this chapter you can:
1. State the cost of reading, appending, inserting in the middle, and deleting from the middle of an array, and explain why they differ.
2. Rebuild `max_subarray_sum` (Kadane's) from a blank file and explain "extend or restart" in one sentence.
3. Run `5-kadane-maximum-subarray/main.py` and explain why the obvious approach needs about 1,500 times more additions.
4. Rebuild `binary_search` from `4-common-array-problems` and say what must be true of the array for it to work.

Check yourself: run `./run_tests.sh 3-arrays`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Array Types](../2-array-types) — Reference
- [Array Operations](../3-array-operations) — Reference
- [Common Array Problems](../4-common-array-problems) — Reference
- [Kadane's Maximum Subarray](../5-kadane-maximum-subarray) — Tier 1 · Running-State DP (extend vs. restart) · measured demo
## Reference: Introduction to Arrays

### Introduction
Arrays are a fundamental data structure that store collections of elements of the same type in contiguous memory locations. 

### What Is an Array?

An Array is a collection or sequence of homogeneous items or elements that can be accesed or replaced at given index positions. In other words it is a group of related items that can be stored one after another in a contiguous portion of the computer's memory. The items could be single or multiple values of variables like integers, strings, DVDs, games, books, anything. An array uses Python's list to hold data.

### Types of arrays

Types of arrays include low level, referential, compact, dynamic arrays.

### Array length and capacity

Array length is the number of items an array currently holds while array capacity is the total number of items the array is designed to hold in the array definition. This is common in Java programming.

### Details
Arrays provide indexed access, allowing efficient retrieval and modification of elements by their position.

Common operations include insertion, deletion, traversal, and searching. Arrays have fixed size in many languages, requiring careful management of capacity.

### Examples
An array of integers: [1, 2, 3, 4, 5]

Accessing element at index 2 gives 3.

### Key Concepts
- Fixed-size collection of elements.  
- Index-based direct access.  
- Homogeneous data types.  
- Efficient for iteration and random access.

### Fixed-size collection of elements
Arrays have a predetermined size that cannot be changed after creation, which can lead to memory inefficiencies if not managed properly.

### Index-based direct access
Elements in an array can be accessed directly using their index, allowing for fast retrieval and updates.

### Homogeneous data types
All elements in an array are of the same data type, ensuring consistency and efficient memory usage.

### Efficient for iteration and random access
Arrays allow for quick traversal of elements and support random access, making them suitable for scenarios where frequent reads and writes are required.

### In-place operations

- Replace elements
- Repeated deletions

### Summary
Arrays form the backbone of many complex data structures and algorithms due to their simplicity and fast access.
