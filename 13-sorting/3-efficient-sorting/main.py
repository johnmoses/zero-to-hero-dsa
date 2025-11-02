# Merge Sort - Python Example

def merge_sort(arr):
    """
    Sorts an array in ascending order using the Merge Sort algorithm.
    This function implements the "divide and conquer" strategy.

    Args:
        arr: A list of comparable elements.

    Returns:
        A new list containing the sorted elements.
    """
    # Base case: A list with zero or one element is already sorted.
    if len(arr) <= 1:
        return arr

    # 1. Divide: Find the middle of the list.
    mid = len(arr) // 2
    
    # Recursively sort the left half.
    left_half = merge_sort(arr[:mid])
    
    # Recursively sort the right half.
    right_half = merge_sort(arr[mid:])

    # 2. Conquer: Merge the two sorted halves.
    return merge(left_half, right_half)

def merge(left, right):
    """
    Merges two sorted lists into a single sorted list.

    Args:
        left: A sorted list.
        right: A sorted list.

    Returns:
        A new sorted list containing all elements from left and right.
    """
    result = []
    left_index = 0
    right_index = 0

    # Compare elements from both lists and append the smaller one to the result.
    while left_index < len(left) and right_index < len(right):
        if left[left_index] < right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Append any remaining elements from the left list.
    # This is necessary if the right list was exhausted first.
    result.extend(left[left_index:])
    
    # Append any remaining elements from the right list.
    # This is necessary if the left list was exhausted first.
    result.extend(right[right_index:])
    
    return result

# Example usage:
arr = [38, 27, 43, 3, 9, 82, 10]
sorted_arr = merge_sort(arr)
print("Sorted array:", sorted_arr)