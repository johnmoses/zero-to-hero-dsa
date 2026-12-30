# Classic D&C (Quickselect — kth smallest)

`TIER: 1` · **Pattern:** Divide & Conquer (prune one side) · **Tags:** Array, Recursion, Quickselect

## A real-world problem
A monitoring system needs the **median response time** of **50,000 requests**, for example to report p50.
**Obvious approach:** sort all the values and read the middle one. That is **714,555 comparisons**.
**Why it breaks:** sorting puts every value in order, but only one position matters. After sorting, almost all of that ordering is thrown away.
**The tool:** pick a pivot and partition: smaller values left, larger right. The pivot lands in its final position, so keep only the side that holds the median and repeat. The side shrinks each time, so that is **141,693 comparisons**, roughly 3n on average.
**Same idea elsewhere:** p95 and p99 latencies, finding the k-th largest value, the median of a stream in batches, picking a split point in a decision tree.
`python main.py` prints the measured numbers.
## Problem

Return the kth **smallest** element (k is 1-based).

```
[7,10,4,3,20,15], k=3 -> 7        k=1 -> 3
```

## When to use this pattern

Find the kth smallest/largest or the median without fully sorting. Signal words:
"kth largest/smallest", "median", "top k" when one value is wanted. Average O(n).

## Key idea

Partition around a pivot (pivot lands at its final index `p`); recurse into only the
half that contains index `k-1`. Discarding one half each step gives O(n) average.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
