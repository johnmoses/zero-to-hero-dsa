"""
Binary Search on Index — rebuild-it-cold walkthrough.

SCENARIO:    An orders table holds 1,000,000 sorted order ids and you must check whether
             one id exists. A linear scan reads up to 1,000,000 entries; binary search
             reads about 40 (two reads per halving step, 20 steps).
             The same idea finds the first bad commit (what `git bisect` does): 1,000
             commits need at most 10 test runs instead of up to 1,000.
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


class _CountingList(list):
    """A list that counts element reads, so the demo can measure cost, not guess it."""
    def __init__(self, *args):
        super().__init__(*args)
        self.reads = 0

    def __getitem__(self, i):
        self.reads += 1
        return super().__getitem__(i)


def first_bad_commit(num_commits, is_bad):
    """Variation: find the first index where a monotone condition flips (git bisect)."""
    low, high, test_runs = 0, num_commits - 1, 0   # assumes the last commit is bad
    while low < high:
        mid = (low + high) // 2
        test_runs += 1
        if is_bad(mid):
            high = mid          # the first bad commit is at mid or earlier
        else:
            low = mid + 1       # mid is good, so the first bad commit is later
    return low, test_runs


def scenario_demo():
    """Real-world scenario: look up an id among 1,000,000 sorted order ids."""
    order_ids = _CountingList(range(0, 2_000_000, 2))      # sorted even ids
    missing = 1_999_999                                     # worst case for a scan: not present

    # Obvious approach: scan from the start until the id is found or the list ends.
    scan_reads = 0
    for value in list.__iter__(order_ids):                  # plain iteration, counted by hand
        scan_reads += 1
        if value == missing:
            break

    # Binary search on the same data. Each halving step reads the middle twice (== then <).
    order_ids.reads = 0
    assert binary_search(order_ids, missing) == -1
    search_reads = order_ids.reads
    assert binary_search(order_ids, 1_234_568) == 617_284   # a present id is found too
    assert scan_reads == 1_000_000 and search_reads <= 2 * 21
    print(f"measured: scan reads = {scan_reads:,} | binary search reads = {search_reads}")

    # Variation: git bisect. Commit 637 broke the tests; every later commit is also bad.
    index, runs = first_bad_commit(1000, lambda c: c >= 637)
    assert index == 637 and runs <= 10
    print(f"measured: first bad commit = {index} found in {runs} test runs (not up to 1,000)")


if __name__ == "__main__":
    assert binary_search([1, 2, 3, 4, 5, 6, 7], 4) == 3   # middle-ish
    assert binary_search([1, 2, 3, 4, 5], 1) == 0         # first element
    assert binary_search([1, 2, 3, 4, 5], 5) == 4         # last element
    assert binary_search([1, 2, 3], 9) == -1              # above range
    assert binary_search([1, 2, 3], 0) == -1              # below range
    assert binary_search([], 1) == -1                     # empty
    assert binary_search([42], 42) == 0                   # single hit
    assert binary_search([42], 7) == -1                   # single miss
    scenario_demo()
    print("Binary Search on Index: all asserts passed")
