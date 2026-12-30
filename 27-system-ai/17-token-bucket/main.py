"""
Token Bucket Rate Limiter — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    An API allows 100 requests a minute. A fixed one-minute counter resets at the
             minute boundary, so a client can send 100 requests just before it and 100 just
             after: 200 requests in two seconds, double the intended rate. A token bucket
             refills smoothly and never allows more than the capacity plus the refill.
PATTERN:     Lazy refill counter — a bucket of tokens that refills at a steady rate; each
             request spends tokens. Allows short bursts while enforcing an average rate.
WHEN TO USE: you must limit how fast clients can call something. Signal words: "rate limit",
             "API quota", "LLM tokens per minute", "throttle", "allow bursts but cap the
             average", "backpressure on a downstream model".

PROBLEM:     allow(cost, now) -> True if the request fits, else False.
               capacity = 10 tokens, refill = 2 tokens/second
               10 requests at t=0 -> all allowed; the 11th -> denied; at t=1s -> 2 more allowed

KEY IDEA:    Do not run a timer that adds tokens. Store (tokens, last_time). On each call,
             compute the elapsed time, add elapsed * rate tokens (capped at capacity), then
             try to spend. State is two numbers, and the cost per request is O(1).
             `cost` can be more than 1, which fits LLM quotas where one request spends
             tokens in proportion to its prompt and output length.

TRADE-OFFS:  Capacity sets the largest burst, the refill rate sets the long-run average.
             Compare with a fixed-window counter (simple, but allows 2x bursts at window
             edges) and a sliding-window log (exact, but O(requests) memory).
             In a distributed setup the bucket state needs a shared store (for example Redis)
             with an atomic update.
"""


class TokenBucket:
    def __init__(self, capacity, refill_per_second, now=0.0):
        self.capacity = capacity
        self.rate = refill_per_second
        self.tokens = float(capacity)     # start full: the first burst is allowed
        self.last = now

    def allow(self, now, cost=1):
        # Lazy refill: add what accrued since the last call, but never exceed capacity.
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if cost <= self.tokens:
            self.tokens -= cost
            return True
        return False                      # a denied request spends nothing


def scenario_demo():
    """Real-world scenario: a 100-requests-per-minute limit that clients can game."""
    limit, window = 100, 60

    allowed_fixed, count, current_window = 0, 0, 0           # obvious approach: a counter that resets each minute
    for request_time in [59.0] * 100 + [60.0] * 100:         # a burst on each side of the boundary
        if int(request_time // window) != current_window:
            current_window, count = int(request_time // window), 0
        if count < limit:
            count += 1
            allowed_fixed += 1

    bucket = TokenBucket(capacity=limit, refill_per_second=limit / window, now=0.0)
    bucket.tokens = 0.0
    bucket.allow(now=59.0, cost=0)                           # let the bucket fill for 59 seconds
    allowed_bucket = sum(bucket.allow(now=t) for t in [59.0] * 100 + [60.0] * 100)
    assert allowed_fixed == 200 and allowed_bucket <= limit + 2
    print(f"measured: fixed-window counter allowed {allowed_fixed} in 1 second | token bucket allowed {allowed_bucket}")
    return {"limit": limit, "naive": allowed_fixed, "pattern": allowed_bucket}


if __name__ == "__main__":
    bucket = TokenBucket(capacity=10, refill_per_second=2)

    # A burst of 10 is allowed at t=0, the 11th is denied.
    assert [bucket.allow(now=0) for _ in range(10)] == [True] * 10
    assert bucket.allow(now=0) is False

    # After 1 second, 2 tokens have refilled: exactly 2 more requests fit.
    assert [bucket.allow(now=1.0) for _ in range(3)] == [True, True, False]

    # Idle for a long time: tokens cap at capacity, so the burst is still only 10.
    assert [bucket.allow(now=1000.0) for _ in range(11)] == [True] * 10 + [False]

    # Variable cost (LLM-style): a 6-token request fits once, the second does not.
    llm = TokenBucket(capacity=10, refill_per_second=1)
    assert llm.allow(now=0, cost=6) is True
    assert llm.allow(now=0, cost=6) is False     # only 4 left, and the denial costs nothing
    assert llm.allow(now=2, cost=6) is True      # 4 + 2 refilled = 6

    # A request larger than capacity can never succeed.
    assert TokenBucket(5, 1).allow(now=100, cost=6) is False

    # Long-run rate: over 100 seconds, about capacity + rate * 100 requests get through.
    steady = TokenBucket(capacity=5, refill_per_second=2)
    allowed = sum(steady.allow(now=t / 10) for t in range(1000))   # 10 attempts/sec for 100s
    assert 5 + 2 * 99 <= allowed <= 5 + 2 * 100, allowed

    scenario_demo()
    print("Token Bucket: all asserts passed")
