"""
Fixed-Size Sliding Window — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A monitoring system stores CPU load once a minute. Which 60-minute stretch was
             the busiest? Re-adding all 60 readings for every start minute repeats almost
             all of the work; a window that adds one reading and drops one does a constant
             amount of work per minute.
PATTERN:     Sliding Window (fixed) — keep a window of EXACTLY k elements and slide
             it one step at a time, updating a running total instead of recomputing.
WHEN TO USE: you need something (max/min/sum/average) over every contiguous block of
             a GIVEN length k. Signal words: "subarray of size k", "window of length
             k", "every k consecutive", "max average of k elements".

THE PROBLEM
  Given a list `nums` and an integer `k`, return the largest sum of any contiguous
  subarray of length exactly k. Assume 1 <= k <= len(nums).
    nums=[2, 1, 5, 1, 3, 2], k=3 -> 9   (the window [5, 1, 3] sums to 9)
    nums=[1, 2, 3, 4],       k=2 -> 7   (the window [3, 4] sums to 7)

THE ONE IDEA THAT MAKES THIS EASY  ("slide, don't recompute")
  The naive way sums each length-k window from scratch: that re-adds k-1 elements
  you already summed last time -> O(n*k). Instead, compute the first window's sum
  once. To move the window one step right, you only change TWO elements: ADD the new
  element entering on the right, SUBTRACT the old one leaving on the left. Each slide
  is O(1), so the whole scan is O(n). The window never changes size — that fixed
  width is exactly what makes the add-one/drop-one trick work.

ANALOGY
  A fixed-length train carriage rolling along a track of numbers. As it advances one
  tie, one number boards at the front and one steps off at the back; you adjust the
  passenger count by that difference, you don't recount everyone.
"""


def max_sum_subarray(nums, k):
    # Sum the first window [0 .. k-1] once. This is the only "full" sum we compute.
    window_sum = sum(nums[:k])
    max_sum = window_sum

    # Slide the window one step at a time. i is the index ENTERING on the right;
    # i - k is the index LEAVING on the left.
    for i in range(k, len(nums)):
        # The O(1) update: add the entering element, drop the leaving one.
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)

    return max_sum


def scenario_demo():
    """Real-world scenario: the busiest 60-minute stretch of CPU load."""
    import random
    rng = random.Random(7)
    n, k = 100_000, 60
    cpu_load = [rng.randint(0, 100) for _ in range(n)]       # one reading per minute

    best, naive_ops = float("-inf"), 0
    for start in range(n - k + 1):
        chunk = cpu_load[start:start + k]                    # obvious approach: re-add the window
        naive_ops += len(chunk)
        best = max(best, sum(chunk))

    assert max_sum_subarray(cpu_load, k) == best             # same answer
    window_ops = 2 * n                                       # one add and one drop per minute, at most
    assert naive_ops > 20 * window_ops
    print(f"measured: busiest 60 min = {best} | naive additions = {naive_ops:,} | window <= {window_ops:,}")
    return {"n": n, "k": k, "naive": naive_ops, "pattern": window_ops}


if __name__ == "__main__":
    assert max_sum_subarray([2, 1, 5, 1, 3, 2], 3) == 9    # window [5,1,3]
    assert max_sum_subarray([1, 2, 3, 4], 2) == 7          # window [3,4]
    assert max_sum_subarray([5, 5, 5], 3) == 15            # k == len: whole array
    assert max_sum_subarray([4, 2, 1, 7], 1) == 7          # k == 1: largest element
    assert max_sum_subarray([-1, -2, -3, -4], 2) == -3     # all negative: least-bad window
    assert max_sum_subarray([3, 1, 2, 1, 3], 2) == 4       # tie-ish windows, first max wins
    scenario_demo()
    print("Fixed-Size Sliding Window: all asserts passed")
