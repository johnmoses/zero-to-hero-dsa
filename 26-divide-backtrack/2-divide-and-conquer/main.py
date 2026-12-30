"""
Divide & Conquer (Merge Sort) — rebuild-it-cold walkthrough.

SCENARIO:    An order system must sort 2,000 orders by timestamp. Repeatedly picking the
             smallest remaining order (selection sort) compares every remaining pair of
             neighbors on every pick, which grows with the square of the count. Splitting the
             list in half, sorting each half, and merging does about n log2 n comparisons.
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


class _Counted:
    """A value that counts how many times it is compared, so the demo measures cost."""
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        _Counted.comparisons += 1
        return self.value < other.value

    def __le__(self, other):
        _Counted.comparisons += 1
        return self.value <= other.value


def scenario_demo():
    """Real-world scenario: sort 2,000 orders by timestamp."""
    import random
    rng = random.Random(29)
    n = 2000
    timestamps = [rng.randrange(10 ** 9) for _ in range(n)]

    orders = [_Counted(t) for t in timestamps]
    _Counted.comparisons = 0
    for i in range(n):                                       # obvious approach: selection sort
        smallest = i
        for j in range(i + 1, n):
            if orders[j] < orders[smallest]:
                smallest = j
        orders[i], orders[smallest] = orders[smallest], orders[i]
    selection_comparisons = _Counted.comparisons
    assert [o.value for o in orders] == sorted(timestamps)

    _Counted.comparisons = 0
    merged = merge_sort([_Counted(t) for t in timestamps])
    merge_comparisons = _Counted.comparisons
    assert [o.value for o in merged] == sorted(timestamps)   # same answer
    assert selection_comparisons > 50 * merge_comparisons // 10
    print(f"measured: selection-sort comparisons = {selection_comparisons:,} | merge-sort comparisons = {merge_comparisons:,}")
    return {"n": n, "naive": selection_comparisons, "pattern": merge_comparisons}


if __name__ == "__main__":
    assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    assert merge_sort([]) == []                       # empty
    assert merge_sort([1]) == [1]                     # single element
    assert merge_sort([2, 1]) == [1, 2]               # two elements
    assert merge_sort([5, 5, 5]) == [5, 5, 5]         # all equal
    assert merge_sort([3, 2, 1]) == [1, 2, 3]         # reversed
    assert merge_sort([-1, 4, -3, 0]) == [-3, -1, 0, 4]  # negatives
    scenario_demo()
    print("Divide & Conquer (Merge Sort): all asserts passed")
