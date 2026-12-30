"""
Kadane's Maximum Subarray — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A trading desk records its profit or loss for each day. Which stretch of
             back-to-back days made the most money? Adding up every possible stretch from
             scratch grows with the square of the number of days; one running value does
             it in a single pass.
PATTERN:     Running-State DP — carry one value forward across a sequence, and at
             each step choose between "extend what I have" and "start fresh."
WHEN TO USE: the problem asks for the best (max/min/longest) over all CONTIGUOUS
             subarrays/substrings. Signal words: "contiguous subarray", "maximum sum",
             "best window", "subarray with the largest ___". If the pieces must be
             adjacent and you're optimizing something, think Kadane first.

THE PROBLEM
  Given a list A, return the largest sum obtainable from any contiguous subarray.
  A subarray must be a run of adjacent elements (you cannot skip around).
    [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6   (the run [4, -1, 2, 1] sums to 6)
    [1, 2, 3]                       -> 6   (take the whole thing)
    [-3, -1, -2]                    -> -1  (all negative: take the least-bad single element)

THE ONE IDEA THAT MAKES THIS EASY  ("extend or restart?")
  Walk left to right. Keep ONE number: best_ending_here = the largest sum of a
  subarray that ENDS exactly at the current element.
  At each new element x you face a single choice:
    - EXTEND the previous run:   best_ending_here + x
    - RESTART a fresh run at x:  x
  You pick whichever is bigger: best_ending_here = max(x, best_ending_here + x).
  Why this is the whole trick: a run ending here is only worth keeping if the stuff
  before it ADDS value. The moment best_ending_here goes negative, it's dragging
  any future run down, so you're better off restarting. That one comparison does it.
  The global answer is just the best "ending here" value we ever saw.

ANALOGY
  A road trip where each stop gives or costs you money. best_ending_here is your
  wallet. If your wallet goes negative, you'd have been richer starting the trip
  right here — so you reset. best_so_far is the fattest your wallet ever got.
"""


def max_subarray_sum(nums):
    # Edge case: no elements means there is no subarray to sum. Caller's contract
    # decides what that means; we return 0 for the empty list here.
    if not nums:
        return 0

    # Seed BOTH trackers with the first element — not 0. Seeding with 0 would be a
    # bug for all-negative inputs: it would wrongly allow the "empty" sum 0 to win
    # over the least-bad single element. Starting at nums[0] forces us to take at
    # least one element, which is what "a subarray" means here.
    best_ending_here = nums[0]  # best sum of a run that ends at the current index
    best_so_far = nums[0]       # best sum seen anywhere so far (our answer)

    # Start at index 1 because index 0 is already baked into the seeds above.
    for x in nums[1:]:
        # THE decision: extend the previous run, or restart fresh at x.
        best_ending_here = max(x, best_ending_here + x)
        # Record it if this run is the best we've ever ended on.
        best_so_far = max(best_so_far, best_ending_here)

    return best_so_far


def scenario_demo():
    """Real-world scenario: the best run of consecutive trading days."""
    import random
    rng = random.Random(5)
    n = 3000
    daily_change = [rng.randint(-100, 100) for _ in range(n)]   # profit or loss per day

    def best_stretch_naive(nums):
        # Obvious approach: try every start day and every end day.
        best, ops = nums[0], 0
        for start in range(len(nums)):
            total = 0
            for end in range(start, len(nums)):
                total += nums[end]
                ops += 1
                best = max(best, total)
        return best, ops

    naive_best, naive_ops = best_stretch_naive(daily_change)
    assert max_subarray_sum(daily_change) == naive_best     # same answer
    assert naive_ops > 1000 * 4
    print(f"measured: best stretch = {naive_best} | naive additions = {naive_ops:,} | running value = {n:,} steps")
    return {"n": n, "naive": naive_ops, "pattern": n}


if __name__ == "__main__":
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6   # classic: [4,-1,2,1]
    assert max_subarray_sum([1, 2, 3]) == 6                          # all positive -> whole array
    assert max_subarray_sum([-3, -1, -2]) == -1                      # all negative -> least-bad element
    assert max_subarray_sum([5]) == 5                                # single element
    assert max_subarray_sum([-5]) == -5                              # single negative element
    assert max_subarray_sum([4, -1, 2, 1]) == 6                      # the winning run on its own
    assert max_subarray_sum([-1, -2, -3, 10]) == 10                  # restart beats dragging negatives
    assert max_subarray_sum([]) == 0                                 # empty -> 0 by our contract
    scenario_demo()
    print("Kadane's Maximum Subarray: all asserts passed")
