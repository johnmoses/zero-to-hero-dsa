"""
Classic D&C (Quickselect — kth smallest) — rebuild-it-cold walkthrough.

SCENARIO:    A monitoring system needs the median response time of 50,000 requests. Sorting
             all of them puts every value in order when only the middle one matters;
             quickselect partitions around a pivot and keeps only the side that contains the
             answer, so the work shrinks geometrically.
PATTERN:     Divide & Conquer, but recurse into only ONE side. Partition around a
             pivot, then keep searching only the half that must contain the answer.
WHEN TO USE: find the kth smallest/largest, or the median, WITHOUT fully sorting.
             Signal: "kth largest/smallest", "median", "top k" when one value (not the
             whole order) is wanted. Average O(n) vs O(n log n) for a full sort.

PROBLEM: return the kth SMALLEST element (k is 1-based).
  [7,10,4,3,20,15], k=3 -> 7        [7,10,4,3,20,15], k=1 -> 3

KEY IDEA: Lomuto-partition around a pivot so smaller elements sit left, larger right;
  the pivot lands at its final sorted index p. If p is the index we want (k-1), done.
  If k-1 < p, recurse left; else recurse right. Unlike quicksort we discard one half
  entirely each step, giving O(n) average time.
"""


def quickselect(nums, k):
    arr = nums[:]            # copy; we partition in place
    target = k - 1           # 0-based index of the kth smallest
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        p = _partition(arr, lo, hi)
        if p == target:
            return arr[p]
        elif p < target:
            lo = p + 1       # answer is in the right half
        else:
            hi = p - 1       # answer is in the left half
    return None              # k out of range


def _partition(arr, lo, hi):
    pivot = arr[hi]          # Lomuto: last element as pivot
    i = lo
    for j in range(lo, hi):
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[hi] = arr[hi], arr[i]  # put pivot at its final spot
    return i


class _Counted:
    """A value that counts how many times it is compared, so the demo measures cost."""
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        _Counted.comparisons += 1
        return self.value < other.value


def scenario_demo():
    """Real-world scenario: the median response time of 50,000 requests."""
    import random
    rng = random.Random(30)
    n = 50_000
    latencies = [rng.randint(1, 100_000) for _ in range(n)]
    k = (n + 1) // 2                                         # the median

    _Counted.comparisons = 0
    by_sorting = sorted(_Counted(x) for x in latencies)[k - 1]   # obvious approach: sort everything
    sort_comparisons = _Counted.comparisons

    _Counted.comparisons = 0
    by_select = quickselect([_Counted(x) for x in latencies], k)
    select_comparisons = _Counted.comparisons
    assert by_sorting.value == by_select.value == sorted(latencies)[k - 1]   # same answer
    assert sort_comparisons > 3 * select_comparisons
    print(f"measured: sort-everything comparisons = {sort_comparisons:,} | quickselect comparisons = {select_comparisons:,}")
    return {"n": n, "naive": sort_comparisons, "pattern": select_comparisons}


if __name__ == "__main__":
    assert quickselect([7, 10, 4, 3, 20, 15], 3) == 7    # 3rd smallest
    assert quickselect([7, 10, 4, 3, 20, 15], 1) == 3    # minimum
    assert quickselect([7, 10, 4, 3, 20, 15], 6) == 20   # maximum
    assert quickselect([5], 1) == 5                       # single element
    assert quickselect([3, 1, 2], 2) == 2                # middle
    assert quickselect([4, 4, 4, 4], 2) == 4             # duplicates
    assert quickselect([1, 2, 3], 5) is None             # k out of range
    scenario_demo()
    print("Classic D&C (Quickselect): all asserts passed")
