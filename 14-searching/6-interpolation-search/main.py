""" 
Interpolation Search
"""
arr = [10, 12, 13, 16, 18, 19, 20, 21, 22, 23, 24, 33, 35, 42, 47]
target = 18

def interpolation_search(arr, target):
    """
    Performs an interpolation search on a sorted array to find the target value.
    This search is an improvement over Binary Search for instances where the 
    values in a sorted array are uniformly distributed.

    Args:
        arr: The sorted list to be searched.
        target: The value to search for.

    Returns:
        The index of the target if found, otherwise -1.
    """
    low, high = 0, len(arr) - 1
    
    # The search continues as long as the bounds are valid and the target 
    # is within the range of the current block.
    while low <= high and target >= arr[low] and target <= arr[high]:
        # If the search space is reduced to one element.
        if low == high:
            if arr[low] == target:
                return low
            return -1
        
        # Estimate the position of the target using the interpolation formula.
        # This is the key part of the interpolation search.
        pos = low + ((target - arr[low]) * (high - low) // (arr[high] - arr[low]))
        
        # If the target is found at the estimated position.
        if arr[pos] == target:
            return pos
        # If the target is larger, search in the right sub-array.
        elif arr[pos] < target:
            low = pos + 1
        # If the target is smaller, search in the left sub-array.
        else:
            high = pos - 1
    
    return -1

print(f"Index of {target}:", interpolation_search(arr, target))
