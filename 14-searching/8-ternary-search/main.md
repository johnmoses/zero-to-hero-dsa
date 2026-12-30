# Ternary Search
`TIER: 2` · Reference
## Where you meet this
The code here searches a sorted array by splitting it into three parts with two probe points. For that job it makes more comparisons than binary search. Ternary search earns its place on a function that rises and then falls, such as profit as a function of price: compare two probes and discard a third of the range.
**Why it matters:** Know the difference: on a sorted array use binary search, and on a single-peak function use ternary search.
**Next:** [Meta search](../10-meta-search).
## What the code shows
`ternary_search(arr, target)` computes `mid1` and `mid2` and keeps the third of the array that can contain the target.
## Key points
- Binary search is the better choice for sorted arrays.
- Ternary search applies to unimodal functions, where it finds the peak.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
