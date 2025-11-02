""" 
Exponential Search
"""

def binary_search(arr, target, left, right):
    """
    Performs a binary search on a sub-array.

    Args:
        arr: The list to be searched.
        target: The value to search for.
        left: The starting index of the sub-array.
        right: The ending index of the sub-array.

    Returns:
        The index of the target if found, otherwise -1.
    """
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def exponential_search(arr, target):
    """
    Performs an exponential search on a sorted array.
    This is useful for unbounded searches, or for arrays where the element 
    is likely to be near the beginning.

    Args:
        arr: The sorted list to be searched.
        target: The value to search for.

    Returns:
        The index of the target if found, otherwise -1.
    """
    # Handle edge case of an empty array
    if not arr:
        return -1
    # Check if the target is the first element
    if arr[0] == target:
        return 0
    
    # Find the range for binary search by repeated doubling.
    index = 1
    while index < len(arr) and arr[index] <= target:
        index *= 2
    
    # Perform binary search within the found range.
    # The range for binary search is from index/2 to min(index, len(arr)-1)
    return binary_search(arr, target, index // 2, min(index, len(arr) - 1))

# Example usage
arr = [10, 12, 15, 17, 18, 19, 21, 23, 24, 33, 35, 42, 47, 50]
target = 18
result = exponential_search(arr, target)
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found in the array")

