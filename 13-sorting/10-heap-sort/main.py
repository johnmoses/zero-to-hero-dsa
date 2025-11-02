def heapify(arr, n, i):
    """
    This function ensures that the subtree rooted at index i is a max-heap.

    Args:
      arr: The array representing the heap.
      n: The size of the heap.
      i: The root index of the subtree to heapify.
    """
    largest = i  # Initialize largest as root
    left_child = 2 * i + 1
    right_child = 2 * i + 2

    # Check if left child exists and is greater than the root
    if left_child < n and arr[left_child] > arr[largest]:
        largest = left_child

    # Check if right child exists and is greater than the largest so far
    if right_child < n and arr[right_child] > arr[largest]:
        largest = right_child

    # If the largest element is not the root, swap them
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Swap
        # Recursively heapify the affected sub-tree
        heapify(arr, n, largest)


def heap_sort(arr):
    """
    The main function to sort an array of given size using Heap Sort.
    """
    n = len(arr)

    # --- 1. Build a max-heap from the input array ---
    # We start from the last non-leaf node and move upwards.
    # A non-leaf node is at index (n//2) - 1.
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # --- 2. Extract elements one by one ---
    # The largest element is at the root (index 0). We move it to the end.
    for i in range(n - 1, 0, -1):
        # Swap the current root (max element) with the last element
        arr[i], arr[0] = arr[0], arr[i]
        # Call heapify on the reduced heap to bring the next largest element to the root
        heapify(arr, i, 0)


# --- Example Usage ---
if __name__ == "__main__":
    sample_array = [12, 11, 13, 5, 6, 7]
    print("Original array:", sample_array)

    heap_sort(sample_array)

    print("Sorted array:", sample_array)
    # Expected Output: Sorted array: [5, 6, 7, 11, 12, 13]