# Dynamic Batching
`TIER: 1` · **Pattern:** Size-or-timeout batching ·
**Tags:** Inference, Throughput, Latency
## A real-world problem
A model server receives **1,000 requests** over one second. Assume each model call costs a fixed 20 ms plus 1 ms per item (replace this with your own measurement).
**Obvious approach:** run one call per request: **21,000 ms** of GPU time.
**Why it breaks:** every call pays the fixed 20 ms again, and the accelerator spends most of its time on that overhead.
**The tool:** hold requests briefly and flush when the batch has 16 requests or the oldest has waited 5 ms. That is **167 calls and 4,340 ms** of GPU time, with a worst wait of **5.0 ms**. Longer waits and bigger batches raise throughput and raise latency.
**Same idea elsewhere:** embedding services, LLM inference servers, batched database writes, log shipping.
`python main.py` prints the measured numbers.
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
