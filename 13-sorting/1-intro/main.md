# Chapter 13: Sorting
## Why this matters
Sorting 2,000 orders with selection sort takes about 2 million comparisons, and merge sort needs about 19,000. Sorting is also the step that makes later steps cheap: binary search, merging intervals, and two pointers all begin by sorting.
## Objective
Choose and implement a sorting algorithm that fits the data and the constraints.
## Key results
By the end of this chapter you can:
1. State the time, extra space, and stability of insertion sort, quicksort, heap sort, merge sort (`3-efficient-sorting`), radix sort, and bucket sort.
2. Implement insertion sort and the quicksort partition step from memory.
3. Choose an algorithm, with a reason, for three cases: nearly sorted data, integers in a small range, and records that must keep their original order for equal keys.
4. Write a custom comparator (`5-custom-comparators`) that sorts records by two fields.
## Path through the chapter
- [Basic Sorting Algorithms](../2-basic-sorts) — Reference
- [Efficient Sorting Algorithms](../3-efficient-sorting) — Reference
- [Sorting Algorithm Analysis](../4-sorting-analysis) — Reference
- [Sorting with Custom Comparators](../5-custom-comparators) — Reference
- [Insertion sort](../7-insertion-sort) — Reference (code only)
- [Quick sort](../8-quick-sort) — Reference (code only)
- [Radix sort](../9-radix-sort) — Reference (code only)
- [Heap sort](../10-heap-sort) — Reference (code only)
- [Bucket sort](../11-bucket-sort) — Reference (code only)
## Reference: Introduction to Sorting

### Introduction
Sorting arranges data in a specific order, typically ascending or descending, enabling efficient searching, data organization, and algorithm optimization.

A sort is formally defined as a rearrangement of a sequence of elements that puts all elements into a non-decreasing order based on the ordering relation on the elements.

### Details
Sorting algorithms vary in complexity and approach, including simple comparison-based methods and advanced divide-and-conquer techniques.

Choosing the right sorting algorithm impacts performance based on data size and characteristics.

### Bubble Sort

Bubble Sort is an algorithm that sorts an array from the lowest value to the highest value.

### Selection Sort

The Selection Sort algorithm finds the lowest value in an array and moves it to the front of the array.

### Insertion Sort

The Insertion Sort algorithm uses one part of the array to hold the sorted values, and the other part of the array to hold values that are not sorted yet.

### Quick Sort

The Quicksort algorithm takes an array of values, chooses one of the values as the 'pivot' element, and moves the other values so that lower values are on the left of the pivot element, and higher values are on the right of it

### Radix Sort

The Radix Sort algorithm sorts an array by individual digits, starting with the least significant digit (the rightmost one).

### Heap Sort

Heap Sort is a comparison-based sorting algorithm that uses a binary heap data structure to build a sorted array. It repeatedly extracts the maximum element from the heap and places it at the end of the sorted portion of the array.

### Merge Sort

Merge Sort is a divide-and-conquer algorithm that recursively splits the input array into smaller sub-arrays, sorts them, and then merges them back together to produce a fully sorted list.

### Bucket Sort

Bucket Sort is a distribution sorting algorithm that works by partitioning an array into a number of buckets. Each bucket is then sorted individually, and the sorted buckets are concatenated to form the final sorted array.

### Topological Sort

Topological Sort is a linear ordering of nodes in a Directed Acyclic Graph (DAG) where for each directed edge from node A to B, node A comes before node B in the ordering. It is commonly used for scheduling tasks with dependencies.


### Examples
Sorting numbers in ascending order for easier searching.

### Key Concepts
- Sorting organizes data predictably.  
- Algorithms vary in efficiency and stability.  
- Crucial for many computer science problems.

### Summary
Understanding sorting fundamentals and algorithms allows effective data handling and algorithm design.
