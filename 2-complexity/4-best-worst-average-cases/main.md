# Best, Worst, and Average Case Complexity  
`TIER: 2` · Reference

## Where you meet this
Looking for a name in an unsorted list: if it is first you stop after one check, and if it is missing you check every entry. A system sized only for the best case fails on the day it is needed. Best, worst, and average case describe the same code on different inputs.
**Why it matters:** Plan for the worst case, and know what input causes it.
**Next:** [Arrays](../../3-arrays).
## Introduction  
Algorithms often have different performance depending on the input case: best, worst, and average.

## Details  
- Best case: Minimum time taken, often trivial inputs.  
- Worst case: Maximum time taken, most difficult inputs.  
- Average case: Expected time over all inputs, usually the most realistic measure.

Analyzing all cases provides a full understanding of algorithm behavior.

## Examples  
For linear search:  
- Best: target is first element (O(1))  
- Worst: target is last or absent (O(n))  
- Average: target randomly located (O(n))

## Key Concepts  
- Worst case guarantees upper bound.  
- Best case shows ideal scenario.  
- Average case helps predict real-world use.

## Summary  
Knowing these cases helps write and choose appropriate algorithms for different scenarios.
