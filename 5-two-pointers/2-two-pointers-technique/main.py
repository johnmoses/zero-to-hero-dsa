"""
Two Pointers (opposite ends) — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A shop lists item prices in sorted order. Which two items cost exactly the
             customer's budget together? Checking every pair grows with the square of the
             list; two pointers that walk inward from both ends need at most one step per
             item, because the list is already sorted.
PATTERN:     Two Pointers — put one pointer at each end of a SORTED array and move
             them toward each other, letting the sortedness decide which side to move.
WHEN TO USE: a SORTED array (or one you can sort) + you need a pair/triplet meeting a
             target, or a symmetric check. Signal words: "sorted", "find two numbers
             that sum to", "pair with difference", "is it a palindrome". The sort is
             what lets you discard half the choices with a single comparison.

THE PROBLEM  (Two Sum on a sorted array)
  Given a list `nums` sorted ascending and a `target`, return the 0-based indices of
  the two values that add up to target, as (i, j) with i < j. Return None if none.
    nums=[1, 2, 4, 7, 11], target=9  -> (1, 3)   (2 + 7 = 9)
    nums=[2, 3, 4],        target=6  -> (0, 2)   (2 + 4 = 6)
    nums=[1, 2, 3],        target=7  -> None     (no pair sums to 7)

THE ONE IDEA THAT MAKES THIS EASY  ("the sort tells you which pointer to move")
  Start lo at the smallest value and hi at the largest. Look at nums[lo] + nums[hi]:
    - too SMALL  -> the only way to get a bigger sum is a bigger left value, so lo += 1
    - too BIG    -> the only way to get a smaller sum is a smaller right value, so hi -= 1
    - exactly    -> done.
  Each step throws away one value that CANNOT be part of any answer, so the whole
  scan is one linear pass instead of checking every pair. That's the payoff over the
  brute-force O(n^2): sortedness turns "try all pairs" into "walk inward once."

ANALOGY
  Two people reading a sorted price list from opposite ends, trying to hit a budget.
  Total too low? The low reader skips up to a pricier item. Too high? The high reader
  steps down to a cheaper one. They meet in the middle having checked each item once.
"""


def two_sum_sorted(nums, target):
    # Two fingers: one on the smallest value, one on the largest.
    lo, hi = 0, len(nums) - 1

    # Stop when the fingers meet — past that there is no "pair" left to form.
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return (lo, hi)
        elif s < target:
            # Sum is too small. nums[lo] is the smallest value still in play, so it
            # can't help any pair reach target with a value <= nums[hi]. Drop it.
            lo += 1
        else:
            # Sum is too big. nums[hi] is the largest value still in play; drop it.
            hi -= 1

    return None


def scenario_demo():
    """Real-world scenario: two items that exactly use up a budget."""
    import random
    rng = random.Random(6)
    n = 3000
    prices = sorted(rng.sample(range(1, 10 ** 6), n))        # sorted prices in cents
    budget = prices[-3] + prices[-1]

    def find_pair_naive(nums, target):
        checks = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                checks += 1
                if nums[i] + nums[j] == target:
                    return (i, j), checks
        return None, checks

    naive_pair, checks = find_pair_naive(prices, budget)
    assert two_sum_sorted(prices, budget) == naive_pair == (n - 3, n - 1)   # same answer
    assert checks > 1000 * 4
    print(f"measured: pair checks = {checks:,} | two pointers <= {n:,} steps")
    return {"n": n, "naive": checks, "pattern": n}


if __name__ == "__main__":
    assert two_sum_sorted([1, 2, 4, 7, 11], 9) == (1, 3)   # 2 + 7
    assert two_sum_sorted([2, 3, 4], 6) == (0, 2)          # 2 + 4
    assert two_sum_sorted([1, 2, 3], 7) is None            # no pair
    assert two_sum_sorted([1, 2], 3) == (0, 1)             # smallest valid array
    assert two_sum_sorted([5], 5) is None                  # single element, no pair
    assert two_sum_sorted([], 0) is None                   # empty
    assert two_sum_sorted([-3, -1, 2, 4], 1) == (0, 3)     # negatives: -3 + 4 = 1
    assert two_sum_sorted([1, 2, 3, 4, 6], 10) == (3, 4)   # answer at the far ends
    scenario_demo()
    print("Two Pointers (opposite ends): all asserts passed")
