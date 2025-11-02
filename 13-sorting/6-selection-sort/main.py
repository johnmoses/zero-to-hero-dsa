""" 
Selection sort

Given an array, [5, 3, 6, 2, 10], write a selection sort algorithm to sort the array in ascending order.
The output should be [2, 3, 5, 6, 10]
"""

def selection_sort(arr):
    """
    Sorts an array in ascending order using the Selection Sort algorithm.

    The algorithm works by dividing the list into two parts: a sorted sublist
    which is built up from left to right, and an unsorted sublist of the
    remaining elements. Initially, the sorted sublist is empty and the unsorted
    sublist is the entire list.

    For each iteration, it finds the smallest element in the unsorted sublist
    and swaps it with the leftmost unsorted element, moving the boundary between
    the sorted and unsorted sublists one element to the right.

    Args:
        arr: A list of comparable elements.
    
    Returns:
        The list sorted in ascending order.
    """
    # Get the total number of elements in the list.
    n = len(arr)

    # Traverse through all array elements. `i` is the boundary between the
    # sorted part (left) and the unsorted part (right).
    for i in range(n):
        # Assume the first element of the unsorted part is the minimum.
        min_index = i

        # Iterate through the unsorted part of the array to find the
        # true minimum element.
        for j in range(i + 1, n):
            # If we find an element smaller than our current minimum,
            # update the index of the minimum element.
            if arr[j] < arr[min_index]:
                min_index = j

        # After finding the minimum element in the unsorted part,
        # swap it with the element at the current boundary `i`.
        # This places the next smallest element in its correct sorted position.
        arr[i], arr[min_index] = arr[min_index], arr[i]
        
    return arr

# Example usage:
print(selection_sort([5, 3, 6, 2, 10]))