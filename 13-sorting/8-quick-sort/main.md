# Quicksort
`TIER: 2` · Reference
## Where you meet this
Quicksort picks a pivot, puts smaller values on one side and larger values on the other, and recurses on both sides. On typical data it is among the fastest sorts in practice.
**Why it matters:** The pivot choice is the whole story: always taking the first element degrades to O(n^2) on sorted input.
**Next:** [Quickselect](../../26-divide-backtrack/4-classic-problems), the one-sided version.
## What the code shows
`quickSort1` takes the first element as the pivot and builds the `left` and `right` lists with list comprehensions. It is short but not in place, because it allocates new lists at every step.
## Key points
- Average time is O(n log n). Worst case is O(n^2).
- This version is not in place and uses extra memory.
- In-place partitioning appears in the quickselect topic.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
