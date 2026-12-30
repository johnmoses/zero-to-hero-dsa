# Stack on a Linked List
`TIER: 2` · Reference
## Where you meet this
A stack on a linked list pushes and pops at the head in constant time and never needs to resize. Each element costs one extra pointer. It suits cases where the maximum size is not known in advance.
**Why it matters:** A linked list has no capacity to outgrow.
**Next:** [Queue on a linked list](../10-linked-list-queues).
## What the code shows
`Node` holds a value and a `next` reference. `Stack.push` and `Stack.pop` change the head. `peek`, `isEmpty`, `getSize`, and `printStack` read it. Each operation is O(1).
## Key points
- Push and pop touch only the head node.
- Memory grows one node at a time.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
