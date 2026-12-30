# Token Bucket Rate Limiter
`TIER: 1` · **Pattern:** Lazy refill counter ·
**Tags:** Rate Limiting, System Design
## A real-world problem
An API allows **100 requests per minute**. A client sends 100 requests at the very end of one minute and 100 at the very start of the next.
**Obvious approach:** a fixed-window counter that resets every minute. It allows **200 requests in one second**, double the intended rate, because both bursts fall in different windows.
**Why it breaks:** the counter forgets everything at the boundary, so the limit is really about each window and not about any one-minute stretch.
**The tool:** a token bucket holds at most 100 tokens and refills smoothly. After the first burst it has almost nothing left, so it allowed **100** requests in that second. Bursts are still possible, but only up to the capacity.
**Same idea elsewhere:** LLM tokens-per-minute quotas, login attempt limits, network traffic shaping, backpressure on a downstream model.
`python main.py` prints the measured numbers.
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
