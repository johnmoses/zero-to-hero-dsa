"""
Binary Search on Index — rebuild-it-cold walkthrough.

PATTERN:     Binary Search — halve a SORTED search space each step by comparing the
             middle against the target.
WHEN TO USE: sorted array; find an element, a boundary, or the first index where a
             condition flips. Signal words: "sorted", "find/search", "O(log n)".

PROBLEM: return the index of `target` in sorted `nums`, or -1 if absent.
  [1,2,3,4,5,6,7], 4 -> 3     [1,2,3], 9 -> -1

KEY IDEA: track a half-open-ish [low, high]. Look at mid. Equal -> done. mid too
  small -> answer is right of mid (low = mid+1). mid too big -> left (high = mid-1).
  Each step discards half the remaining space -> O(log n).
"""


def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2  # // avoids float; no overflow concern in Python
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1   # target can only be to the right
        else:
            high = mid - 1  # target can only be to the left
    return -1


if __name__ == "__main__":
    assert binary_search([1, 2, 3, 4, 5, 6, 7], 4) == 3   # middle-ish
    assert binary_search([1, 2, 3, 4, 5], 1) == 0         # first element
    assert binary_search([1, 2, 3, 4, 5], 5) == 4         # last element
    assert binary_search([1, 2, 3], 9) == -1              # above range
    assert binary_search([1, 2, 3], 0) == -1              # below range
    assert binary_search([], 1) == -1                     # empty
    assert binary_search([42], 42) == 0                   # single hit
    assert binary_search([42], 7) == -1                   # single miss
    print("Binary Search on Index: all asserts passed")
