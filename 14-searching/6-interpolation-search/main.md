# Interpolation Search
`TIER: 2` · Reference
## Where you meet this
Looking up a name in a phone book, you open near the front for an "A" and near the back for a "W". Interpolation search estimates the position from the value itself, and on evenly spread sorted data it takes about log log n steps.
**Why it matters:** It beats binary search only when the values are roughly uniform.
**Next:** [Exponential search](../7-exponential-search).
## What the code shows
`interpolation_search(arr, target)` estimates a position from `arr[low]`, `arr[high]`, and the target, then narrows the range. The sample array has 15 sorted values and the target is 18.
## Key points
- Average on uniform data: O(log log n).
- Worst case on skewed data: O(n).
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
