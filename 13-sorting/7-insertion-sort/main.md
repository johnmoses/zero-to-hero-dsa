# Insertion Sort
`TIER: 2` · Reference
## Where you meet this
Most people sort a hand of playing cards by taking each new card and sliding it left into place. That is insertion sort. It is quick on data that is already nearly sorted, and production sort routines use it for small pieces.
**Why it matters:** Its cost depends on how out of order the input is, from about n steps to about n squared.
**Next:** [Quicksort](../8-quick-sort).
## What the code shows
`insertionSort1` shifts larger items one place to the right and drops the current item into the gap. `insertionSort2` swaps adjacent items until the current one is in place, which does more writes for the same result.
## Key points
- Best case (already sorted) is O(n). Worst case (reverse sorted) is O(n^2).
- It sorts in place and is stable.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
