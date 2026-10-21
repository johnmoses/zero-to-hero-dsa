"""
Binary Search on the Answer — rebuild-it-cold walkthrough.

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


if __name__ == "__main__":
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    assert min_eating_speed([1], 1) == 1              # one pile, one hour
    assert min_eating_speed([1000000000], 2) == 500000000  # big pile, two hours
    assert min_eating_speed([4, 4, 4], 3) == 4        # exactly one pile per hour
    print("Binary Search on the Answer: all asserts passed")
