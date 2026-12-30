# Linear Search
`TIER: 2` · Reference

## Where you meet this
Finding one customer in an unsorted list of 200 rows is fine with a scan. At 200 million rows it is not, and the scan has to read up to every row.
**Why it matters:** Linear search is the right answer only when the data has no useful order.
**Next:** [Binary search](../3-binary-search).
## Introduction
Linear search sequentially scans each element to find a target, suitable for unsorted data.

## Details
Simple implementation with O(n) time complexity. Can be used on any list type.

Inefficient for large datasets but easy to implement.

## Examples
Searching for a number in an unsorted array.

## Key Concepts
- Checks elements one-by-one.  
- Works on unsorted data.  
- Time complexity O(n).

## Summary
Linear search is basic but versatile for small or unsorted datasets.
