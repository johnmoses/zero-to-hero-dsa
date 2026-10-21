"""
Top-K Elements — rebuild-it-cold walkthrough.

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


if __name__ == "__main__":
    assert find_top_k_elements([3, 1, 4, 1, 5, 9, 2, 6, 5], 3) == [5, 6, 9]
    assert find_top_k_elements([1, 2, 3], 1) == [3]            # single largest
    assert find_top_k_elements([5, 4, 3, 2, 1], 5) == [1, 2, 3, 4, 5]  # k == len
    assert find_top_k_elements([4, 4, 4], 2) == [4, 4]         # duplicates kept
    assert find_top_k_elements([1, 2], 0) == []               # k == 0
    assert find_top_k_elements([-5, -1, -3], 2) == [-3, -1]    # negatives
    print("Top-K Elements: all asserts passed")
