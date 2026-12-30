# Radix Sort
`TIER: 2` · Reference
## Where you meet this
Sorting 10 million fixed-width ids or phone numbers digit by digit, starting from the least significant, avoids comparing whole numbers. The cost grows with the number of digits times the number of items.
**Why it matters:** When keys are integers of bounded size, you can beat n log n without comparisons.
**Next:** [Bucket sort](../11-bucket-sort).
## What the code shows
`radixSort` sorts by one digit at a time using `counting_sort_for_radix` for each digit. The sample `[170, 45, 75, 90, 802, 24, 2, 66]` becomes `[2, 24, 45, 66, 75, 90, 170, 802]`.
## Key points
- Each digit pass must be stable.
- Time is O(d * (n + k)) for d digits and a digit range of k.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
