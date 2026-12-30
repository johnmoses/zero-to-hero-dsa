"""
Top-K Elements — rebuild-it-cold walkthrough.

SCENARIO:    A service handled 50,000 requests this hour. Show the 10 slowest, or the 10
             most-searched queries ("trending"). Sorting everything costs about n log n
             comparisons and holds all n values; a size-k heap makes about one comparison
             per item and never holds more than k.
PATTERN:     Heap for Top-K — keep a size-k MIN-heap of the best candidates seen so
             far. The root is the weakest of your current top-k, so it's the one to
             evict when something better arrives.
WHEN TO USE: k largest/smallest, k most frequent, k closest points, running median,
             merge k sorted lists. Signal words: "top k", "k largest/smallest",
             "k closest". Full sort is O(n log n); this is O(n log k) — better when k << n.

PROBLEM: return the k largest values of `nums`, sorted ascending.
  nums=[3,1,4,1,5,9,2,6,5], k=3 -> [5, 6, 9]

KEY IDEA (why a MIN-heap for the LARGEST k): the smallest of your kept elements sits
  at the root. A new value only matters if it beats that weakest kept value; if so,
  pop the root and push the newcomer. The heap never exceeds size k, so each push/pop
  is O(log k).
"""

import heapq


def find_top_k_elements(nums, k):
    if k <= 0:
        return []
    min_heap = []  # holds the k largest seen so far; root = smallest of them
    for num in nums:
        if len(min_heap) < k:
            heapq.heappush(min_heap, num)
        elif num > min_heap[0]:        # beats the weakest kept value
            heapq.heapreplace(min_heap, num)  # pop root, push num in one step
    return sorted(min_heap)            # sort for a deterministic result


class _Counted:
    """A number that counts how many times it is compared, so the demo measures cost."""
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        _Counted.comparisons += 1
        return self.value < other.value

    def __gt__(self, other):
        _Counted.comparisons += 1
        return self.value > other.value


def top_k_frequent(items, k):
    """Variation: trending items. Count first, then keep the k biggest (count, item) pairs."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    top = find_top_k_elements([(c, item) for item, c in counts.items()], k)
    return [item for _, item in reversed(top)]          # most frequent first


def scenario_demo():
    """Real-world scenario: the 10 slowest requests out of 50,000."""
    import random
    rng = random.Random(4)
    latencies_ms = [rng.randint(1, 10_000) for _ in range(50_000)]

    _Counted.comparisons = 0
    by_sorting = sorted(_Counted(x) for x in latencies_ms)[-10:]
    sort_comparisons = _Counted.comparisons

    _Counted.comparisons = 0
    by_heap = find_top_k_elements([_Counted(x) for x in latencies_ms], 10)
    heap_comparisons = _Counted.comparisons

    assert [c.value for c in by_sorting] == [c.value for c in by_heap]   # same answer
    assert sort_comparisons > 5 * heap_comparisons, (sort_comparisons, heap_comparisons)
    print(f"measured: sort-everything comparisons = {sort_comparisons:,} | "
          f"size-10 heap comparisons = {heap_comparisons:,}")

    # Variation: trending searches. The heap never holds more than k=2 candidates.
    queries = ["rag"] * 5 + ["hnsw"] * 3 + ["bfs"] * 2 + ["dp"]
    assert top_k_frequent(queries, 2) == ["rag", "hnsw"]


if __name__ == "__main__":
    assert find_top_k_elements([3, 1, 4, 1, 5, 9, 2, 6, 5], 3) == [5, 6, 9]
    assert find_top_k_elements([1, 2, 3], 1) == [3]            # single largest
    assert find_top_k_elements([5, 4, 3, 2, 1], 5) == [1, 2, 3, 4, 5]  # k == len
    assert find_top_k_elements([4, 4, 4], 2) == [4, 4]         # duplicates kept
    assert find_top_k_elements([1, 2], 0) == []               # k == 0
    assert find_top_k_elements([-5, -1, -3], 2) == [-3, -1]    # negatives
    scenario_demo()
    print("Top-K Elements: all asserts passed")
