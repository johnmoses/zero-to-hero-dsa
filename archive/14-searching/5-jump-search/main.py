""" 
Jump Search
"""
import math

arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
target = 55

def jump_search(arr, target):
    """
    Performs a jump search on a sorted array to find the target value.

    Args:
        arr: The sorted list to be searched.
        target: The value to search for.

    Returns:
        The index of the target if found, otherwise -1.
    """
    n = len(arr)
    # Determine the block size to be jumped
    m = int(math.sqrt(n))
    prev, curr = 0, 0
    
    # Jump ahead in blocks to find the block where the element may be present.
    # This loop will find the block where the target element might be.
    while curr < n and arr[curr] < target:
        prev = curr
        curr += m
        # Ensure 'curr' does not go beyond the array length.
        if curr >= n:
            curr = n
    
    # Perform a linear search in the identified block starting from 'prev'.
    for i in range(prev, min(curr, n)):
        if arr[i] == target:
            return i
    
    # Return -1 if the element is not found
    return -1

print(f"Index of {target}:", jump_search(arr, target))
