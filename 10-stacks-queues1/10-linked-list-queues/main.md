# Queue on a Linked List
`TIER: 2` · Reference
## Where you meet this
A queue on a linked list keeps a pointer to each end. Adding at the rear and removing from the front are both constant time, without the shifting an array queue needs.
**Why it matters:** Two end pointers are what make both ends cheap.
**Next:** [Deques](../../11-stacks-queues2/4-deque).
## What the code shows
`Queue` holds `front` and `rear` references. `push` links a new node after `rear`, and `pop` takes the node at `front`. Both are O(1). The first push on an empty queue sets both ends.
## Key points
- Enqueue at the rear is O(1).
- Dequeue from the front is O(1).
- Both pointers must be reset when the queue becomes empty.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
