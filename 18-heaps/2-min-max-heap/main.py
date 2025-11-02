# Min and Max Heap - Python Example

# Import the heapq module for heap operations.
import heapq

# Initialize empty lists to be used as a min-heap and a simulated max-heap.
min_heap = []
max_heap = []

# A list of numbers to be pushed onto the heaps.
numbers = [5, 3, 8, 1]

for num in numbers:
    # --- Min-Heap ---
    # Push the number directly onto the min_heap.
    # The heapq module ensures the smallest element is always at the root.
    heapq.heappush(min_heap, num)

    # --- Max-Heap Simulation ---
    # Python's heapq is a min-heap. To simulate a max-heap, we can push the
    # negation of the numbers. The smallest negative number will be the largest
    # original number.
    heapq.heappush(max_heap, -num)

print("Min heap order (ascending):")
# Loop until the min_heap is empty.
while min_heap:
    # heappop removes and returns the smallest element.
    # This will print the numbers in ascending order: 1, 3, 5, 8.
    print(heapq.heappop(min_heap))

print("\nMax heap order (descending):")
# Loop until the max_heap is empty.
while max_heap:
    # heappop removes the smallest element (e.g., -8, then -5, etc.).
    # We negate the result to get the original, largest number back.
    # This will print the numbers in descending order: 8, 5, 3, 1.
    print(-heapq.heappop(max_heap))

# Expected output:
# Min heap order (ascending):
# 1
# 3
# 5
# 8
#
# Max heap order (descending):
# 8
# 5
# 3
# 1
