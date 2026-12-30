# Heap Sort
`TIER: 2` · Reference
## Where you meet this
Heap sort builds a max-heap and repeatedly moves the largest element to the end. It sorts in place with a guaranteed O(n log n) time, which is why it appears where memory and worst-case time both matter.
**Why it matters:** It trades the speed of quicksort in practice for a guaranteed worst case and no extra memory.
**Next:** [Heaps](../../18-heaps).
## What the code shows
`heapify` restores the heap rule for one subtree. `heap_sort` heapifies the whole array and then repeatedly swaps the root with the last unsorted item and shrinks the heap.
## Key points
- Worst case is O(n log n).
- It sorts in place but is not stable.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
