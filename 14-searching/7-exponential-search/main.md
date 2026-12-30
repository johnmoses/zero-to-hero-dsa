# Exponential Search
`TIER: 2` · Reference
## Where you meet this
Searching a sorted, append-only log whose length you do not know: check positions 1, 2, 4, 8, and so on until you pass the target, then binary search that range. The cost depends on where the target is, not on the whole size.
**Why it matters:** It makes binary search usable when you do not know where the end is.
**Next:** [Ternary search](../8-ternary-search).
## What the code shows
`exponential_search` doubles an index while the value there is not larger than the target, then calls `binary_search` on the range it found.
## Key points
- Time is O(log p), where p is the position of the target.
- It works on unbounded or very large sorted data.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
