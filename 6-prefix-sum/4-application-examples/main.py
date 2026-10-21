"""
Prefix Sum Applications (Subarray Sum Equals K) — rebuild-it-cold walkthrough.

PATTERN:     Prefix Sum + Hash Map — the sum of a subarray (i, j] is prefix[j] -
             prefix[i]. To count subarrays with a target sum, remember how often each
             prefix sum has occurred and look up the complement.
WHEN TO USE: count/find subarrays with an exact sum (values may be negative, so the
             sliding window does NOT apply). Signal words: "number of subarrays summing
             to k", "contiguous sum equals", "count ranges with sum = target".

PROBLEM: count contiguous subarrays of `nums` whose sum equals `k`.
  nums=[1,1,1], k=2 -> 2        nums=[1,2,3], k=3 -> 2  ([1,2] and [3])

KEY IDEA: let running be the prefix sum up to the current index. A subarray ending
  here sums to k exactly when some earlier prefix equalled running - k. So keep a
  map {prefix_sum: how many times seen}; at each step add seen[running - k] to the
  answer, then record running. Seed seen[0] = 1 so a prefix that itself equals k counts.
"""

from collections import defaultdict


def subarray_sum(nums, k):
    seen = defaultdict(int)
    seen[0] = 1          # empty prefix: lets a subarray from index 0 count
    running = 0
    count = 0
    for num in nums:
        running += num
        count += seen[running - k]   # earlier prefixes that make a k-sum end here
        seen[running] += 1
    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2          # [1,1] twice
    assert subarray_sum([1, 2, 3], 3) == 2          # [1,2] and [3]
    assert subarray_sum([1, 2, 3], 7) == 0          # none
    assert subarray_sum([], 0) == 0                 # empty input
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4  # includes negatives
    assert subarray_sum([0, 0, 0], 0) == 6          # every subarray sums to 0
    print("Prefix Sum Applications: all asserts passed")
