# Search in Rotated Sorted Array - Python Example

def search_rotated(arr, target):
    """
    Searches for a target value in a rotated sorted array.

    Args:
        arr: The rotated sorted list to be searched.
        target: The value to search for.

    Returns:
        The index of the target if found, otherwise -1.
    """
    low, high = 0, len(arr)-1
    while low <= high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid
        # Check if the left half is sorted
        if arr[low] <= arr[mid]:
            # If target is in the sorted left half
            if arr[low] <= target < arr[mid]:
                high = mid-1
            else:
                # Target is in the unsorted right half
                low = mid+1
        else:  # The right half is sorted
            # If target is in the sorted right half
            if arr[mid] < target <= arr[high]:
                low = mid+1
            else:
                # Target is in the unsorted left half
                high = mid-1
    return -1

arr = [4,5,6,7,0,1,2]
print("Index of 0:", search_rotated(arr, 0))
Warning