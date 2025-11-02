# Priority Queue Applications: Heap Sort - Python Example

# This function ensures that the subtree rooted at index 'i' is a max heap.
# 'n' is the size of the heap.
def heapify(arr, n, i):
    # Initialize 'largest' as the root of the subtree
    largest = i
    # Calculate the indices of the left and right children
    left = 2 * i + 1
    right = 2 * i + 2

    # Check if the left child exists and is greater than the current largest element
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Check if the right child exists and is greater than the current largest element
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If the largest element is not the root, swap them
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Swap
        # Recursively call heapify on the affected subtree to maintain the max heap property
        heapify(arr, n, largest)

# The main function to sort an array of given size using Heap Sort
def heap_sort(arr):
    n = len(arr)

    # --- Step 1: Build a max heap from the input array ---
    # We start from the last non-leaf node (n//2 - 1) and go up to the root.
    # This ensures that each subtree is heapified, resulting in a full max heap.
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # --- Step 2: Extract elements from the heap one by one ---
    # The largest element is at the root (index 0). We move it to the end of the array.
    for i in range(n - 1, 0, -1):
        # Swap the current root (max element) with the last element of the heap
        arr[i], arr[0] = arr[0], arr[i]
        # Call heapify on the reduced heap (size 'i') to bring the next largest element to the root
        heapify(arr, i, 0)

# --- Example Usage ---
# Define an unsorted array
arr = [12, 11, 13, 5, 6, 7]
# Call heap_sort to sort the array in place
heap_sort(arr)
# Print the sorted array
print("Sorted array is:", arr)