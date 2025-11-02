# Heap Introduction - Python Example

# Import the heapq module, which provides an implementation of the heap queue algorithm, also known as the priority queue algorithm.
import heapq

# Initialize an empty list. In Python, a list can be used as a min-heap.
# A min-heap is a binary tree where the parent node is always smaller than or equal to its children.
# This means the smallest element is always at the root (the first element of the list).
heap = []

# heappush adds an item to the heap, maintaining the heap property.
# After this push, the heap is [5].
heapq.heappush(heap, 5)
# After pushing 3, the heap is rearranged to [3, 5] to keep the smallest element at the root.
heapq.heappush(heap, 3)
# After pushing 8, the heap becomes [3, 5, 8]. The internal structure ensures that 3 is the root.
heapq.heappush(heap, 8)

print("Heap elements popped in order:")
# The loop continues as long as the heap is not empty.
while heap:
    # heappop removes and returns the smallest item from the heap.
    # 1st iteration: pops 3 (the smallest element). Heap becomes [5, 8].
    # 2nd iteration: pops 5 (the new smallest element). Heap becomes [8].
    # 3rd iteration: pops 8 (the last element). Heap becomes [].
    print(heapq.heappop(heap))

# Expected output:
# Heap elements popped in order:
# 3
# 5
# 8
