"""
Monotonic Deque — rebuild-it-cold walkthrough.

PATTERN:     a double-ended queue of indices kept in sorted order so the current
             window's max (or min) is always at the front. Add at the back (evicting
             worse candidates), drop from the front when it slides out of range.
WHEN TO USE: sliding-window maximum/minimum in O(n). Signal: "max/min of every window
             of size k", and a plain scan per window would be O(n*k).

PROBLEM: return the max of each contiguous window of size k.
  nums=[1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]

KEY IDEA: the deque holds indices whose values are decreasing. A new element evicts
  every smaller value from the back (they can never be the max while it's around),
  so the front is always the window's max. Pop the front when its index falls out of
  the window. Each index enters and leaves once -> O(n).
"""

from collections import deque


def max_sliding_window(nums, k):
    dq = deque()   # indices, values decreasing; front = current window max
    result = []
    for i, num in enumerate(nums):
        # Evict smaller values from the back: they can't be max while num is in range.
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        # Drop the front if it has slid out of the window [i-k+1 .. i].
        if dq[0] == i - k:
            dq.popleft()
        # Record the max once the first full window is formed.
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1, 2, 3, 4], 2) == [2, 3, 4]       # increasing
    assert max_sliding_window([4, 3, 2, 1], 2) == [4, 3, 2]       # decreasing
    assert max_sliding_window([5, 5, 5], 2) == [5, 5]             # all equal
    assert max_sliding_window([7], 1) == [7]                      # k == 1
    assert max_sliding_window([2, 1, 3], 3) == [3]               # k == len
    print("Monotonic Deque: all asserts passed")
