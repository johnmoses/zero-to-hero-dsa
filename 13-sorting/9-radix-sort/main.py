""" 
Radix Sort

This sorts an array by individual digits, starting with the least significant digit (the rightmost one).

Sample Input: [170, 45, 75, 90, 802, 24, 2, 66]

Correct Sample Output: [2, 24, 45, 66, 75, 90, 170, 802]
"""
def radixSort(arr):
    """
    Sorts a list of non-negative integers using the Radix Sort algorithm.

    Radix Sort is a non-comparative sorting algorithm that sorts integers by
    processing individual digits. It processes the numbers from the least
    significant digit (rightmost) to the most significant digit (leftmost).
    For each digit, it uses a stable sorting algorithm, like Counting Sort,
    to sort the numbers based on that digit.

    Args:
        arr (list): The list of non-negative integers to be sorted.

    Returns:
        list: The sorted list.
    """
    # 1. Find the maximum number in the list to determine the number of digits.
    if not arr:
        return []
    max_num = max(arr)

    # 2. Initialize the exponent `exp` to 1 (for the 1s place).
    #    We will perform counting sort for every digit place (1s, 10s, 100s...).
    exp = 1
    while max_num // exp > 0:
        # Use a stable sort (Counting Sort) to sort the numbers based on the
        # digit at the current place value `exp`.
        counting_sort_for_radix(arr, exp)
        # Move to the next digit place (10s, 100s, etc.).
        exp *= 10
    return arr

def counting_sort_for_radix(arr, exp):
    """
    A stable Counting Sort implementation used as a subroutine for Radix Sort.
    It sorts the input list `arr` based on the digit at the `exp` place.

    Args:
        arr (list): The list to be sorted.
        exp (int): The current digit's place value (e.g., 1, 10, 100).
    """
    n = len(arr)
    # `output` is the temporary list that will hold the sorted values.
    output = [0] * n
    # `count` will store the frequency of digits (0-9).
    count = [0] * 10

    # Step A: Store the count of occurrences of each digit (0-9) at the current `exp` place.
    for i in range(n):
        digit = (arr[i] // exp) % 10
        count[digit] += 1

    # Step B: Modify `count` so that each index now contains the actual
    # position of that digit in the `output` list. This is a cumulative count.
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Step C: Build the `output` list. We iterate backwards to make the sort stable.
    # A stable sort maintains the relative order of records with equal keys.
    i = n - 1
    while i >= 0:
        digit = (arr[i] // exp) % 10
        # Get the correct position from the cumulative `count` array.
        output_index = count[digit] - 1
        output[output_index] = arr[i]
        # Decrement the count for the next element with the same digit.
        count[digit] -= 1
        i -= 1

    # Step D: Copy the sorted elements from `output` back to the original list `arr`.
    # Now, `arr` is sorted according to the digit at the current `exp` place.
    for i in range(n):
        arr[i] = output[i]

# Example usage:
print(radixSort([170, 45, 75, 90, 802, 24, 2, 66]))
