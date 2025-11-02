# Heap Operations - Python Example

# This function, often called "sift-down", restores the max-heap property.
# It takes a subtree rooted at index 'i' and ensures that the parent is the largest element.
# It assumes the subtrees below 'i' are already heapified.
def heapify(arr, n, i):
    largest = i  # Initialize largest as the root of the subtree
    left = 2 * i + 1    # Index of the left child
    right = 2 * i + 2   # Index of the right child

    # Check if the left child exists and is greater than the current largest element.
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Check if the right child exists and is greater than the current largest element.
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If the largest element is not the root 'i', swap them.
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Perform the swap
        # Recursively call heapify on the affected subtree to continue sifting down.
        heapify(arr, n, largest)

# This function inserts a new value into the max-heap, maintaining the heap property.
# This process is often called "sift-up".
def insert(heap, val):
    # Add the new element to the end of the list (maintaining the complete tree structure).
    heap.append(val)
    current = len(heap) - 1  # Index of the new element

    # Move up the tree, swapping with the parent if the new element is larger.
    while current > 0:
        parent = (current - 1) // 2  # Calculate parent index
        # If the child is larger than its parent, swap them.
        if heap[current] > heap[parent]:
            heap[current], heap[parent] = heap[parent], heap[current]
            current = parent  # Move up to the parent's index to continue checking.
        else:
            # If the heap property is satisfied, stop.
            break

# This function removes and returns the largest element (the root) from the heap.
def extract_max(heap):
    if not heap:
        return None  # Return None if the heap is empty.
    
    max_val = heap[0]  # The largest value is always at the root (index 0).
    
    # If this is the last element in the heap, just pop it.
    if len(heap) == 1:
        heap.pop()
        return max_val
    
    # Move the last element of the heap to the root.
    heap[0] = heap.pop()
    
    # Call heapify on the root to sift the new root down to its correct position,
    # restoring the max-heap property.
    heapify(heap, len(heap), 0)
        
    return max_val

# --- Usage Example ---
heap = []
# The insert function builds the max-heap.
insert(heap, 3)  # heap: [3]
insert(heap, 4)  # heap: [4, 3]
insert(heap, 9)  # heap: [9, 3, 4]
insert(heap, 5)  # heap: [9, 5, 4, 3]
insert(heap, 2)  # heap: [9, 5, 4, 3, 2]

# The final array represents the max-heap structure.
print("Max heap array:", heap)

# extract_max removes the root (9) and restructures the heap.
print("Extract max:", extract_max(heap))

# The heap after removing the max element. The new root is 5.
print("Heap after extraction:", heap)

# Expected output:
# Max heap array: [9, 5, 4, 3, 2]
# Extract max: 9
# Heap after extraction: [5, 3, 4, 2]
