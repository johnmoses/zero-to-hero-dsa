""" 
Quick Sort using list comprehension

Sample Input: [64, 34, 25, 12, 22, 11, 90, 5]

Sample Output: [5, 11, 12, 22, 25, 34, 64, 90]
"""
def quickSort1(arr):
    """
    Sorts an array using a recursive Quick Sort algorithm with list comprehensions.

    This implementation is concise but not in-place, meaning it uses extra memory
    to create sub-arrays for the left and right partitions at each step.

    Args:
        arr (list): The list to be sorted.

    Returns:
        list: A new list containing the sorted elements.
    """
    # Base case: A list with 0 or 1 elements is, by definition, already sorted.
    if len(arr) <= 1:
        return arr
    else:
        # 1. Choose a pivot. Here, we simply pick the first element of the list.
        #    Note: This pivot choice can lead to poor performance on sorted or
        #    reverse-sorted lists (O(n^2)).
        pivot = arr[0]

        # 2. Partition the rest of the list (arr[1:]) into two sub-lists:
        #    - `left`: contains all elements smaller than the pivot.
        #    - `right`: contains all elements greater than or equal to the pivot.
        left = [x for x in arr[1:] if x < pivot]
        right = [x for x in arr[1:] if x >= pivot]

        # 3. Recursively sort the sub-lists and combine the results.
        #    The final list is formed by concatenating the sorted `left` part,
        #    the pivot itself, and the sorted `right` part.
        return quickSort1(left) + [pivot] + quickSort1(right)

def quickSort2(arr):
    """
    This is an identical implementation to quickSort1.
    """
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0]
        left = [x for x in arr[1:] if x < pivot]
        right = [x for x in arr[1:] if x >= pivot]
        return quickSort2(left) + [pivot] + quickSort2(right)

# Example usage:
print("Result from quickSort1:", quickSort1([64, 34, 25, 12, 22, 11, 90, 5]))
print("Result from quickSort2:", quickSort2([64, 34, 25, 12, 22, 11, 90, 5]))
