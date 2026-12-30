# Token Bucket Rate Limiter
`TIER: 1` · **Pattern:** Lazy refill counter ·
**Tags:** Rate Limiting, System Design
## Problem
Limit how fast a client can call a service, allowing short bursts while capping the average rate.
**Example**
```
capacity=10, refill=2/s
10 requests at t=0 -> allowed; 11th -> denied; at t=1s -> 2 more allowed
```
## When to use this pattern
API quotas, LLM tokens-per-minute limits, throttling a downstream model.
## Key idea
Store only `(tokens, last_time)`. On each call, add `elapsed * rate` tokens (capped at capacity), then spend `cost` if enough remain. `cost` can exceed 1 for token-based quotas.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../3-caching-strategies`](../3-caching-strategies) and [`../19-dynamic-batching`](../19-dynamic-batching). See [`../../PATTERNS.md`](../../PATTERNS.md).
