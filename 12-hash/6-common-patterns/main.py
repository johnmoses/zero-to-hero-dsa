"""
Hashing for O(1) Lookup — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

PATTERN:     Hash Map as memory — trade space for time by remembering what you've
             already seen (and WHERE), so each later lookup is O(1) instead of a scan.
WHEN TO USE: you catch yourself asking "have I seen this before?" or "does the thing
             I need already exist?" Signal words: "find a pair/complement", "has a
             duplicate", "count occurrences", "group by", "first unique". If a brute
             force re-scans the data to answer a membership question, hash it instead.

THE PROBLEM  (Two Sum — UNSORTED input, return indices)
  Given a list `nums` (any order) and a `target`, return the indices (i, j) of the
  two values that add up to target, or None. Exactly one pair is assumed if any.
    nums=[2, 7, 11, 15], target=9 -> (0, 1)   (2 + 7)
    nums=[3, 2, 4],      target=6 -> (1, 2)   (2 + 4)
    nums=[3, 3],         target=6 -> (0, 1)   (uses two different 3s)

CONTRAST WITH THE SORTED VERSION (see 5-two-pointers/2)
  If the array were sorted you'd use two pointers in O(1) space. Here it is NOT
  sorted — sorting would cost O(n log n) AND lose the original indices. So instead
  we spend O(n) memory to buy O(1) lookups. Same problem, different tool, because
  the input's shape changed. Recognizing WHY the tool changes is the real lesson.

THE ONE IDEA THAT MAKES THIS EASY  ("remember as you go, ask about the complement")
  Walk the list once. For the current value `num`, the partner it needs is
  `complement = target - num`. Ask the map: "have I already passed that complement?"
    - YES -> we found the pair; return the stored index and the current one.
    - NO  -> record `num -> its index`, so a FUTURE element can find us.
  We only ever look backward, and the map answers each "have I seen it?" in O(1).
  One pass, O(n) time, O(n) space.

WHY STORE num *BEFORE* vs *AFTER* the check matters
  We check the complement FIRST, then store the current num. Checking first means a
  value can never match itself using its own single occurrence — it can only pair
  with an EARLIER element. That's exactly why [3, 3] correctly returns (0, 1): when
  we reach the second 3, the first 3 is already in the map.
"""


def two_sum(nums, target):
    seen = {}  # value -> the index where we last saw it
    for i, num in enumerate(nums):
        complement = target - num
        # Ask about the partner BEFORE recording ourselves (see docstring).
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i  # remember this value so a later element can find it
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)    # 2 + 7
    assert two_sum([3, 2, 4], 6) == (1, 2)         # 2 + 4, not (0,0)
    assert two_sum([3, 3], 6) == (0, 1)            # two distinct equal values
    assert two_sum([1, 2, 3], 7) is None           # no pair
    assert two_sum([], 5) is None                  # empty
    assert two_sum([5], 5) is None                 # single element can't pair with itself
    assert two_sum([-1, -2, -3, -4], -6) == (1, 3) # negatives: -2 + -4
    assert two_sum([0, 4, 3, 0], 0) == (0, 3)      # two zeros
    print("Hashing for O(1) Lookup: all asserts passed")
