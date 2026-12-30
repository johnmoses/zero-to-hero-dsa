# Monotonic Deque

`TIER: 1` · **Pattern:** Monotonic Deque · **Tags:** Deque, Sliding Window

## A real-world problem
An SLO dashboard shows the worst latency over the last **60 seconds**, updated every second, over **100,000 samples**.
**Obvious approach:** take the maximum of each 60-sample window. That is **5,996,460 comparisons**.
**Why it breaks:** consecutive windows overlap in 60 minus one samples. A sample that is smaller than a newer sample in the same window can never again be the maximum, yet it is still compared every time.
**The tool:** keep a deque of candidates, in decreasing order. New samples push out smaller ones from the back, and expired samples leave from the front. The front is always the window maximum. Each sample enters and leaves once, so that is **at most 200,000 operations**.
**Same idea elsewhere:** rolling highs and lows in trading, peak load over a time window, sliding-window maximum in image processing.
`python main.py` prints the measured numbers.
## Problem

Return the maximum of each contiguous window of size `k`.

```
Input:  nums = [1,3,-1,-3,5,3,6,7], k = 3  -> [3,3,5,5,6,7]
```

## When to use this pattern

Sliding-window maximum/minimum in O(n), where a per-window scan would be O(n·k).

## Key idea

A deque of indices with decreasing values keeps the window max at the front. A new
element evicts smaller values from the back; the front is dropped when it slides out
of range. Each index enters and leaves once → O(n). See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
