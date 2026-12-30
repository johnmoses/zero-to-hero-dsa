"""
Binary Search on the Answer — rebuild-it-cold walkthrough.

SCENARIO:    A job runner must clear a backlog of batches within a deadline. What is the
             slowest (cheapest) processing speed that still finishes in time? Trying speeds
             1, 2, 3... checks every candidate; because "fast enough" is monotone (if speed s
             works, every faster speed works), binary search finds the boundary in about
             log2(max speed) checks.
PATTERN:     Binary Search on the Answer — don't search an array, search the RANGE of
             possible answers. If "is answer x feasible?" is monotonic (false... then
             true...), binary-search the smallest feasible x.
WHEN TO USE: "minimize the maximum" / "maximize the minimum" / "smallest capacity or
             rate that still works." You can't index into an array, but you CAN write
             a feasibility check that only flips once as x grows.

PROBLEM (min eating speed): piles[i] bananas; must finish within `h` hours. At speed
  s, pile i takes ceil(piles[i]/s) hours. Return the smallest integer s that finishes
  in time.
    piles=[3,6,7,11], h=8  -> 4      piles=[30,11,23,4,20], h=5 -> 30

KEY IDEA: hours(s) only DECREASES as s grows, so "finishes within h" is monotonic:
  false for small s, true for large s. Binary-search s in [1 .. max(piles)] for the
  first speed where feasible(s) is true.
"""

import math


def min_eating_speed(piles, h):
    def hours_needed(speed):
        return sum(math.ceil(p / speed) for p in piles)

    lo, hi = 1, max(piles)          # slowest useful speed .. fastest ever needed
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_needed(mid) <= h:  # feasible -> try to go slower (smaller speed)
            hi = mid
        else:                       # too slow -> must speed up
            lo = mid + 1
    return lo                       # first feasible speed


def scenario_demo():
    """Real-world scenario: the slowest throughput that still meets a deadline."""
    import random
    rng = random.Random(12)
    batches = [rng.randint(1, 5000) for _ in range(200)]      # jobs in each batch
    deadline_hours = 400

    checks = {"count": 0}
    real_ceil = math.ceil

    def counting_ceil(x):
        checks["count"] += 1
        return real_ceil(x)

    math.ceil = counting_ceil
    try:
        speed = 1                                             # obvious approach: try every speed
        while sum(math.ceil(b / speed) for b in batches) > deadline_hours:
            speed += 1
        naive_checks = checks["count"] // len(batches)

        checks["count"] = 0
        assert min_eating_speed(batches, deadline_hours) == speed      # same answer
        search_checks = checks["count"] // len(batches)
    finally:
        math.ceil = real_ceil

    assert search_checks <= 13 and naive_checks > 50 * search_checks
    print(f"measured: slowest speed that works = {speed} | linear tries = {naive_checks:,} | binary search tries = {search_checks}")
    return {"speed": speed, "naive": naive_checks, "pattern": search_checks, "jobs": len(batches)}


if __name__ == "__main__":
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    assert min_eating_speed([1], 1) == 1              # one pile, one hour
    assert min_eating_speed([1000000000], 2) == 500000000  # big pile, two hours
    assert min_eating_speed([4, 4, 4], 3) == 4        # exactly one pile per hour
    scenario_demo()
    print("Binary Search on the Answer: all asserts passed")
