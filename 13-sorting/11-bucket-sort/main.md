# Bucket Sort
`TIER: 2` · Reference
## Where you meet this
Sorting 1 million exam scores between 0 and 100: put each score in the bucket for its range, sort each small bucket, and join them. If values spread evenly, the work is close to linear.
**Why it matters:** Knowing the distribution of the data is what lets you skip comparisons.
**Next:** [Searching](../../14-searching).
## What the code shows
`bucket_sort` distributes values into buckets, sorts each bucket with `insertion_sort`, and concatenates the buckets in order.
## Key points
- Average time is O(n + k) when values are spread evenly.
- If everything lands in one bucket, it degrades to the cost of the inner sort.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
