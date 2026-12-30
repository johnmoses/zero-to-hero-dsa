# Queue on an Array
`TIER: 2` · Reference
## Where you meet this
A print server's queue of 100,000 jobs is built on a list that adds at the end and removes from the front. Removing the first element of a list shifts every other element left, so each dequeue costs O(n) here.
**Why it matters:** This is the textbook reason to prefer a deque or a linked list for long queues.
**Next:** [Queue on a linked list](../10-linked-list-queues).
## What the code shows
`Queue` keeps values in a list. `push` appends. `pop` calls `values.pop(0)`, which shifts the remaining elements, so dequeue is O(n). `peek`, `back`, `size`, `isEmpty`, and `clear` are also provided.
## Key points
- Enqueue at the end is O(1) on average.
- Dequeue from the front of a list is O(n).
- `collections.deque` gives O(1) at both ends.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
