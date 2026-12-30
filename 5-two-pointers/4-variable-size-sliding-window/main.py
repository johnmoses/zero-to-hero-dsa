"""
Variable-Size Sliding Window — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    An API gateway logs requests per second. Find the SHORTEST stretch of
             consecutive seconds that used up a 50,000-request budget (the fastest burst).
             Re-adding every stretch from every start second does about 4.5 million additions
             for 5,000 seconds of data; a sliding window does at most 10,000.
PATTERN:     Sliding Window (variable) — grow the window by moving `end`, and whenever
             the window is "valid enough," shrink from `start` to look for a better one.
WHEN TO USE: you want the LONGEST or SHORTEST contiguous run satisfying a constraint,
             and the window has monotonic behavior (adding an element only pushes a
             running quantity one way). Signal words: "smallest subarray with sum >=",
             "longest substring with at most K distinct", "minimum window containing".

THE PROBLEM
  Given a positive `target` and a list `nums` of positive numbers, return the length
  of the SHORTEST contiguous subarray whose sum is >= target, or 0 if none exists.
    target=7, nums=[2, 3, 1, 2, 4, 3] -> 2   ([4, 3] sums to 7, length 2)
    target=4, nums=[1, 4, 4]          -> 1   ([4] alone already reaches 4)
    target=11, nums=[1, 1, 1]         -> 0   (whole array sums to 3 < 11)

THE ONE IDEA THAT MAKES THIS EASY  ("grow to become valid, shrink to stay minimal")
  Unlike the fixed window, the width here CHANGES. Two pointers bound a window
  [start .. end]. Walk `end` forward, adding each element to a running sum — this
  GROWS the window until it first satisfies "sum >= target". The moment it does,
  stop growing and SHRINK from the left: drop nums[start] and advance start while
  the window is still valid, recording the length each time. Shrinking finds the
  tightest window ending at this `end`; growing again finds the next candidate.
  Because the numbers are positive, adding only ever increases the sum and removing
  only ever decreases it — that monotonicity is what makes the single sweep correct.

ANALOGY
  An elastic band stretched over the numbers. You stretch the right edge until the
  band "covers enough," then pull the left edge in as far as you can while it still
  covers enough — the tightest fit — before stretching right again.
"""


def min_subarray_len(target, nums):
    start = 0
    curr_sum = 0
    min_len = float("inf")  # "no valid window found yet"

    # `end` grows the window one element at a time.
    for end in range(len(nums)):
        curr_sum += nums[end]  # the element entering on the right

        # Window is valid (sum >= target). Shrink from the left as far as we can
        # while it STAYS valid — each shrink might give a shorter answer.
        while curr_sum >= target:
            min_len = min(min_len, end - start + 1)
            curr_sum -= nums[start]  # the element leaving on the left
            start += 1

    # If min_len was never updated, no window ever reached target.
    return min_len if min_len != float("inf") else 0


def scenario_demo():
    """Real-world scenario: shortest burst that exhausts a request budget."""
    import random
    rng = random.Random(1)
    n, budget = 5000, 50_000
    requests_per_second = [rng.randint(1, 100) for _ in range(n)]

    def shortest_burst_naive(target, nums):
        # Obvious approach: from every start second, keep adding until the budget is reached.
        best, ops = float("inf"), 0
        for s in range(len(nums)):
            total = 0
            for e in range(s, len(nums)):
                total += nums[e]
                ops += 1
                if total >= target:
                    best = min(best, e - s + 1)
                    break
        return (best if best != float("inf") else 0), ops

    naive_len, naive_ops = shortest_burst_naive(budget, requests_per_second)
    assert min_subarray_len(budget, requests_per_second) == naive_len   # same answer
    window_ops = 2 * n   # each element enters once and leaves at most once
    assert naive_ops > 100 * window_ops, naive_ops
    print(f"measured: shortest burst = {naive_len}s | naive additions = {naive_ops:,} "
          f"| sliding window <= {window_ops:,}")


if __name__ == "__main__":
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2    # [4,3]
    assert min_subarray_len(4, [1, 4, 4]) == 1             # single element suffices
    assert min_subarray_len(11, [1, 1, 1]) == 0            # never reaches target
    assert min_subarray_len(6, [10]) == 1                  # one big element
    assert min_subarray_len(100, []) == 0                  # empty input
    assert min_subarray_len(8, [1, 2, 3, 4, 5]) == 2       # [4,5] or [3,5]-> len 2
    assert min_subarray_len(15, [1, 2, 3, 4, 5]) == 5      # need the whole array
    scenario_demo()
    print("Variable-Size Sliding Window: all asserts passed")
