"""
Search in Rotated Sorted Array — rebuild-it-cold walkthrough.

PATTERN:     Binary Search (variant) — even when the array is rotated, ONE half of
             [low..mid..high] is always sorted; search that half's range to decide
             which side to keep.
WHEN TO USE: a sorted array that's been rotated at an unknown pivot; still want
             O(log n). Signal words: "rotated sorted array", "find target in O(log n)".

PROBLEM: distinct values, sorted then rotated. Return index of `target` or -1.
  [4,5,6,7,0,1,2], 0 -> 4     [4,5,6,7,0,1,2], 3 -> -1

KEY IDEA: at each step, mid splits the array into two halves and at least one of
  them is still in sorted order. Figure out which (compare nums[low] to nums[mid]).
  If target lies within that sorted half's value range, keep it; else keep the other.
"""


def search_rotated(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[low] <= nums[mid]:          # left half [low..mid] is sorted
            if nums[low] <= target < nums[mid]:
                high = mid - 1              # target is inside the sorted left
            else:
                low = mid + 1
        else:                               # right half [mid..high] is sorted
            if nums[mid] < target <= nums[high]:
                low = mid + 1               # target is inside the sorted right
            else:
                high = mid - 1
    return -1


if __name__ == "__main__":
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4   # in the rotated tail
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 4) == 0   # at the pivot start
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 2) == 6   # last element
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1  # absent
    assert search_rotated([1, 2, 3, 4, 5], 4) == 3         # not actually rotated
    assert search_rotated([], 1) == -1                     # empty
    assert search_rotated([5], 5) == 0                     # single hit
    assert search_rotated([5], 1) == -1                    # single miss
    print("Search in Rotated Sorted Array: all asserts passed")
