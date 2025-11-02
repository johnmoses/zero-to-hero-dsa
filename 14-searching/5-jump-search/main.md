# Jump Search

## Introduction

Jump Search is a searching algorithm designed for sorted arrays. It aims to be faster than a linear search by checking fewer elements. It works by "jumping" ahead in fixed steps, then performing a smaller linear search in the identified block.

## Details

The algorithm first divides the array into blocks of a specific size, with the optimal jump size being the square root of the array's length (√n). It jumps from the start of one block to the next until it finds a block where the target element could be located. This happens when the last element of the current block is greater than the target. Once this block is identified, a simple linear search is performed from the beginning of that block to find the element.

## Examples

Target: 55 Array: [0, 8, 13, 21, 34, 55, 89, 144, 233, 377] Jump Step: 3 (√10)

Check arr[0] (0). Continue.
Jump to arr[3] (21). Continue.
Jump to arr[6] (89). Target must be in the previous block (index 3 to 6).
Linear search from index 3:
arr[4] is 34.
arr[5] is 55. Element found.
Key Concepts
Sorted Array: The input array must be sorted.
Jump Step: The array is traversed in jumps of a fixed size, optimally √n.
Combined Search: It combines jumping to find a block and linear search to find the element within it.
Time Complexity: The time complexity is O(√n), which is between Linear Search (O(n)) and Binary Search (O(log n)).

## Summary

Jump Search offers a performance improvement over Linear Search for sorted arrays by reducing the number of elements to check. It achieves O(√n) complexity by jumping through blocks of size √n and then performing a linear scan. It's a useful trade-off when the cost of jumping back, as in a binary search, is high.