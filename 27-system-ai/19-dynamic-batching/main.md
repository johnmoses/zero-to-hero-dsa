# Dynamic Batching
`TIER: 1` · **Pattern:** Size-or-timeout batching ·
**Tags:** Inference, Throughput, Latency
## Problem
Group incoming requests into batches of at most `max_batch`, where no request waits more than `max_wait_ms`.
**Example**
```
arrivals 0, 2, 3, 20, 21   max_batch=4, max_wait=5
-> [0, 2, 3] flushed at 5,  [20, 21] flushed at 25
```
## When to use this pattern
Each call has a high fixed cost that a batch shares: GPU inference, embedding calls, batched database writes.
## Key idea
Flush on whichever comes first: the batch is full, or the oldest request has waited `max_wait_ms`. Sorting candidates by length also cuts padding waste for offline jobs.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../17-token-bucket`](../17-token-bucket). See [`../../PATTERNS.md`](../../PATTERNS.md).
