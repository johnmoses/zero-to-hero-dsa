# Efficient Sorting Algorithms
`TIER: 2` · Reference

## Where you meet this
Merge sort splits the list, sorts each half, and merges them. It makes about n log2 n comparisons: roughly 20 million for 1,000,000 records, against about 500 billion for a quadratic sort.
**Why it matters:** Dividing the work is what turns n squared into n log n.
**Next:** [Divide and conquer](../../26-divide-backtrack/2-divide-and-conquer).
## Introduction
Efficient sorting algorithms include Merge Sort, Quick Sort, and Heap Sort, employing divide-and-conquer or data structure techniques.

## Details
These algorithms have better time complexity, typically O(n log n), suitable for large datasets.

Merge Sort divides arrays and merges sorted subarrays; Quick Sort partitions based on pivots; Heap Sort uses heap data structure properties.

## Examples
Merge sort recursively divides and merges sorted arrays.

## Key Concepts
- Divide and conquer principle.  
- Recursive implementations common.  
- Stable or unstable depending on algorithm.

## Summary
Efficient sorts enable high-performance sorting for large, complex data.
