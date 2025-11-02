# Bubble Sort - Python Example

def bubble_sort(arr):
    """
    Sorts an array in ascending order using the Bubble Sort algorithm.

    Args:
        arr: A list of comparable elements.
    """
    n = len(arr)  # Get the number of elements in the array

    # Traverse through all array elements.
    # The outer loop runs from 0 to n-1.
    for i in range(n):
        # The inner loop runs from the first element to the (n-i-1)th element.
        # The range of the inner loop shrinks in each iteration of the outer loop,
        # because the largest elements are "bubbled" to the end of the array.
        for j in range(0, n-i-1):
            # Compare the current element with the next one.
            if arr[j] > arr[j+1]:
                # If the current element is greater than the next, swap them.
                arr[j], arr[j+1] = arr[j+1], arr[j]

# Example usage:
arr = [64, 34, 25, 12, 22, 11, 90]
bubble_sort(arr)
print("Sorted array:", arr)
