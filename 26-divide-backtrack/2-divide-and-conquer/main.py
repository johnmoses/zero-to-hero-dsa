"""
Divide & Conquer (Merge Sort) — rebuild-it-cold walkthrough.

PATTERN:     Divide & Conquer — split the problem in half, solve each half
             recursively, then COMBINE the results. The combine step is where the real
             work happens.
WHEN TO USE: a problem that splits cleanly into independent halves whose solutions
             merge cheaply. Signal: "sort", "count inversions", "closest pair",
             anything with a tidy "merge two solved halves" step.

PROBLEM: sort a list ascending.
  [38,27,43,3,9,82,10] -> [3,9,10,27,38,43,82]

KEY IDEA: a 0/1-element list is already sorted (base case). Otherwise sort the left
  and right halves, then MERGE them: repeatedly take the smaller front element of the
  two sorted halves. Merging two sorted lists is linear, and there are log n levels of
  splitting -> O(n log n), stable, with O(n) extra space.
"""


def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]                 # base case: already sorted
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])      # conquer left half
    right = merge_sort(arr[mid:])     # conquer right half
    return _merge(left, right)        # combine


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:       # <= keeps equal elements stable
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])           # one side is now empty; append the rest
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    assert merge_sort([]) == []                       # empty
    assert merge_sort([1]) == [1]                     # single element
    assert merge_sort([2, 1]) == [1, 2]               # two elements
    assert merge_sort([5, 5, 5]) == [5, 5, 5]         # all equal
    assert merge_sort([3, 2, 1]) == [1, 2, 3]         # reversed
    assert merge_sort([-1, 4, -3, 0]) == [-3, -1, 0, 4]  # negatives
    print("Divide & Conquer (Merge Sort): all asserts passed")
