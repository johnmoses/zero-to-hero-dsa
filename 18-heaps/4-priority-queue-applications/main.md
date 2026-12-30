# Priority Queue Applications
`TIER: 2` · Reference

## Where you meet this
A ride-hailing app matches the nearest driver, a router sends urgent packets first, and heap sort orders data by repeatedly taking the top of a heap.
**Why it matters:** Whenever a program repeatedly asks for the smallest or largest item, a priority queue is the answer.
**Next:** [Top-k](../5-top-k-problems).
## Introduction
Priority queues use heap structures to manage ordered elements allowing fast access to the highest or lowest priority item.

## Details
Common applications include:

- **Heap Sort:** Uses a heap to sort elements efficiently in O(n log n).  
- **Dijkstra’s Algorithm:** Utilizes min-heaps for shortest path computations.  
- **Huffman Coding:** Builds optimal prefix codes using priority queues.

Priority queues underpin many practical algorithms where dynamic priority ordering is needed.

## Examples
Heap sort builds a max heap and extracts maximum elements iteratively to sort the array.

## Key Concepts
- Priority queues provide efficient priority-based operations.  
- Heap data structure enables logarithmic insertion and extraction.  
- Widely used in graph algorithms and compression schemes.

## Summary
Priority queues empower a broad range of algorithms by efficiently managing ordered data.
