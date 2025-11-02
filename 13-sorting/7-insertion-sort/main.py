""" 
Insertion Sort algorithm 
It uses one part of the array to hold the sorted values, and the other part of the array to hold values that are not sorted yet.

Sample Input 1:
    arr = [64, 34, 25, 12, 22, 11, 90, 5]

Correct Sample Output 1:
    [5, 11, 12, 22, 25, 34, 64, 90]
"""

def insertionSort1(arr):
    """
    Sorts an array using the classic Insertion Sort algorithm.

    This implementation iterates from the second element to the end. For each
    element ('cur'), it finds the correct position for it within the already
    sorted part of the array (elements to its left) by shifting all larger
    elements one position to the right. It then inserts 'cur' into the created gap.
    This is an in-place and efficient implementation.

    Args:
        arr: A list of comparable elements.
    
    Returns:
        The sorted list.
    """
    # Start from the second element (index 1) as the first element is already "sorted".
    for k in range(1, len(arr)):
        # `cur` is the element we want to insert into the sorted portion.
        cur = arr[k]
        # `j` is the pointer to the last element in the sorted portion.
        j = k

        # Move elements of the sorted portion (arr[0...j-1]) that are greater
        # than `cur` one position to their right.
        while j > 0 and arr[j-1] > cur:
            arr[j] = arr[j-1]
            j -= 1
        
        # Place `cur` at its correct position in the sorted portion.
        arr[j] = cur
    return arr


def insertionSort2(arr):
    """
    Sorts an array using an alternative, less efficient Insertion Sort method.

    This version works by removing the current element from the list (`pop`),
    finding its correct insertion index by scanning the sorted part, and then
    inserting it back into the list (`insert`). While functionally correct,
    the use of `pop` and `insert` in a loop can lead to worse performance
    (O(N^2) with higher constant factors) compared to the shifting method
    in `insertionSort1`.

    Args:
        arr: A list of comparable elements.

    Returns:
        The sorted list.
    """
    # Iterate from the second element to the end of the array.
    for i in range(1, len(arr)):
        # The default insertion point is the element's current position.
        insert_index = i
        # Remove the current element to be re-inserted later.
        current_value = arr.pop(i)

        # Iterate backwards from the element just before the original `i`.
        for j in range(i - 1, -1, -1):
            # If an element in the sorted part is greater than our value,
            # it means we need to insert *before* it.
            if arr[j] > current_value:
                insert_index = j
        
        # Insert the value at the determined correct index.
        arr.insert(insert_index, current_value)
    return arr


# Example usage:
print("Result from insertionSort1:", insertionSort1([64, 34, 25, 12, 22, 11, 90, 5]))
print("Result from insertionSort2:", insertionSort2([64, 34, 25, 12, 22, 11, 90, 5]))