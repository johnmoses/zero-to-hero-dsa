"""
Dynamic Batching — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A GPU model call costs a fixed 20 ms plus 1 ms per item (an assumed cost model;
             measure your own). Serving 1,000 requests one at a time takes 21,000 ms of GPU time.
             Grouping requests that arrive within a few milliseconds shares the fixed cost, at
             the price of a bounded wait.
PATTERN:     Size-or-timeout batching — hold requests briefly, then run them together when the
             batch is full OR the oldest request has waited long enough.
WHEN TO USE: each call has a high fixed cost that a batch shares. Signal words: "GPU inference
             throughput", "embedding API calls", "batch writes to a database", "latency
             budget of a few milliseconds". One-at-a-time wastes the accelerator; waiting
             forever for a full batch wastes the user's time.

PROBLEM:     Requests arrive as (arrival_ms, id). Group them into batches with at most
             `max_batch` requests, where no request waits more than `max_wait_ms`.
               arrivals 0, 2, 3, 20, 21   max_batch=4, max_wait=5
               -> [0, 2, 3] flushed at 5,  [20, 21] flushed at 25

KEY IDEA:    Two flush triggers, whichever comes first:
             1. SIZE: the batch reaches max_batch -> flush now.
             2. TIME: the oldest request in the batch has waited max_wait -> flush at
                      (oldest arrival + max_wait), even if the batch is small.
             The time limit bounds the worst-case added latency. The size limit bounds
             memory and keeps the batch within what the hardware runs efficiently.
             Bonus: sorting a batch's candidates by length cuts padding waste, because every
             sequence in a batch is padded to the longest one.

TRADE-OFFS:  Bigger max_batch and longer max_wait raise throughput and raise latency. Pick them
             from the latency SLO. Real servers also batch by a total-token budget and use
             continuous batching (adding sequences between decoding steps), which this
             simplified version does not model.
"""


def form_batches(arrivals, max_batch, max_wait_ms):
    """arrivals: sorted list of arrival times. Returns [(flush_time, [request indexes])]."""
    batches, current, deadline = [], [], None
    for idx, t in enumerate(arrivals):
        # If the open batch would already have been flushed before this request arrived, flush it.
        if current and t >= deadline:
            batches.append((deadline, current))
            current, deadline = [], None
        if not current:
            deadline = t + max_wait_ms         # the first request starts the clock
        current.append(idx)
        if len(current) == max_batch:           # size trigger: flush immediately
            batches.append((t, current))
            current, deadline = [], None
    if current:
        batches.append((deadline, current))
    return batches


def padding_waste(lengths, batches):
    # Tokens spent on padding: every sequence is padded up to its batch's longest.
    return sum(max(lengths[i] for i in b) * len(b) - sum(lengths[i] for i in b) for b in batches)


def length_aware_batches(lengths, max_batch):
    # Group similar lengths together to cut padding (order of service changes, so use it
    # when latency is not strict, for example offline embedding jobs).
    order = sorted(range(len(lengths)), key=lambda i: lengths[i])
    return [order[i:i + max_batch] for i in range(0, len(order), max_batch)]


def scenario_demo():
    """Real-world scenario: batch 1,000 inference requests that arrive over one second."""
    import random
    rng = random.Random(35)
    arrivals = sorted(rng.uniform(0, 1000) for _ in range(1000))     # ~1 request per millisecond
    fixed_ms, per_item_ms = 20.0, 1.0                                # assumed cost model

    one_at_a_time = len(arrivals) * (fixed_ms + per_item_ms)         # obvious approach: one call per request
    batches = form_batches(arrivals, max_batch=16, max_wait_ms=5)
    batched = sum(fixed_ms + per_item_ms * len(members) for _, members in batches)
    worst_wait = max(flush - arrivals[i] for flush, members in batches for i in members)
    assert worst_wait <= 5 + 1e-9 and batched < one_at_a_time / 4
    print(f"measured: one at a time = {one_at_a_time:,.0f} ms GPU time | batched = {batched:,.0f} ms in {len(batches)} calls | worst wait = {worst_wait:.1f} ms")
    return {"n": len(arrivals), "naive": round(one_at_a_time), "pattern": round(batched), "calls": len(batches), "wait": f"{worst_wait:.1f}"}


if __name__ == "__main__":
    # Worked example from the docstring: time trigger flushes small batches.
    got = form_batches([0, 2, 3, 20, 21], max_batch=4, max_wait_ms=5)
    assert got == [(5, [0, 1, 2]), (25, [3, 4])]

    # Size trigger: a full batch flushes at the arrival of its last request, before the deadline.
    got = form_batches([0, 1, 2, 3, 4, 5], max_batch=3, max_wait_ms=100)
    assert got == [(2, [0, 1, 2]), (5, [3, 4, 5])]

    # A request arriving exactly at the deadline starts a new batch.
    assert form_batches([0, 5], max_batch=8, max_wait_ms=5) == [(5, [0]), (10, [1])]

    # Edge cases: no requests, and a single request waits the full timeout.
    assert form_batches([], 4, 5) == []
    assert form_batches([7], 4, 5) == [(12, [0])]

    # Latency bound: no request waits longer than max_wait_ms.
    arrivals = [0, 1, 3, 4, 9, 10, 11, 30, 31, 55]
    for flush_time, members in form_batches(arrivals, max_batch=3, max_wait_ms=6):
        assert all(flush_time - arrivals[i] <= 6 for i in members)

    # Padding waste: sorting by length beats arrival order on mixed lengths.
    lengths = [5, 120, 8, 100, 7, 110, 6, 90]
    by_arrival = [[0, 1, 2, 3], [4, 5, 6, 7]]
    by_length = length_aware_batches(lengths, max_batch=4)
    assert padding_waste(lengths, by_length) < padding_waste(lengths, by_arrival)

    scenario_demo()
    print("Dynamic Batching: all asserts passed")
