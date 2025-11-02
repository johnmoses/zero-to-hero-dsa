# Top K Elements - Python Example

import heapq

def find_top_k_elements(arr, k):
    """
    Finds the top K largest elements in a list using a min-heap.

    Args:
        arr: A list of numbers.
        k: The number of top elements to find.

    Returns:
        A list containing the top K largest elements.
    """
    # If k is not a positive number, return an empty list as there are no elements to find.
    if k <= 0:
        return []
    
    # Initialize an empty min-heap. This heap will store the k largest elements found so far.
    min_heap = []
    
    # Iterate through each number in the input array.
    for num in arr:
        # If the heap currently has fewer than k elements, we can directly add the current number.
        # The heapq library will ensure the heap property is maintained.
        if len(min_heap) < k:
            heapq.heappush(min_heap, num)
        # If the current number is larger than the smallest element in the heap (which is at the root, min_heap[0]),
        # it means the current number is a candidate for being in the top k.
        elif num > min_heap[0]:
            # To make space for the new larger number, we first remove the smallest element from the heap.
            heapq.heappop(min_heap)
            # Then, we add the new larger number to the heap.
            heapq.heappush(min_heap, num)
            
    # After iterating through all the numbers, the min_heap contains the top k largest elements.
    return min_heap

# Example usage
# Define a sample list of numbers.
arr = [3, 1, 4, 1, 5, 9, 2, 6, 5]
# Set the value of k to find the top 3 elements.
k = 3
# Call the function with the sample array and k.
result = find_top_k_elements(arr, k)
# Print the final list of top k elements.
print(f"Top {k} elements are: {result}")