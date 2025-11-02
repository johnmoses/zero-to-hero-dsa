# Binary Search - Python Example

def binary_search(arr, target):
    # Initialize pointers for the start and end of the array.
    low, high = 0, len(arr) - 1
    # Loop until the search interval is empty.
    while low <= high:
        # Calculate the middle index.
        mid = (low + high) // 2
        # If the middle element is the target, return its index.
        if arr[mid] == target:
            return mid
        # If the target is greater, ignore the left half.
        elif arr[mid] < target:
            low = mid + 1
        # If the target is smaller, ignore the right half.
        else:
            high = mid -1
    # If the target is not found, return -1.
    return -1

arr = [1,2,3,4,5,6,7]
print("Index of 4:", binary_search(arr, 4))
