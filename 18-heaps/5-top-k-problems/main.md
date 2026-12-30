# Top-K Elements

`TIER: 1` · **Pattern:** Heap / Top-K · **Tags:** Heap, Priority Queue

## The engine (real-world problem)
A service handled **50,000 requests** this hour. The on-call dashboard shows the **10
slowest**. Search teams show the "trending" 10 queries in the same way.
**Obvious approach:** sort all 50,000 values and take the last 10. That cost about
**715,000 comparisons** in our run and holds every value in memory.
**Why it breaks:** you do not need an order for the other 49,990 values. Sorting spends
effort on ranking things you will throw away.
**The tool:** keep a heap of the best 10 so far. A new value only matters if it beats the
weakest of the 10. That cost about **50,000 comparisons**, roughly one per request, and the
heap never holds more than 10 values. `python main.py` prints the measured numbers.
## Problem

Return the `k` largest values of `nums`, sorted ascending.

```
Input:  nums = [3,1,4,1,5,9,2,6,5], k = 3  -> [5, 6, 9]
```

## When to use this pattern

k largest/smallest, k most frequent, k closest points, running median, merge k
sorted lists. Signal words: "top k", "k largest/smallest", "k closest".

## Key idea

Keep a size-k **min**-heap of the best candidates. Its root is the weakest kept
value, so a newcomer only matters if it beats the root — then pop the root and push
it. O(n log k), better than a full O(n log n) sort when k ≪ n. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
