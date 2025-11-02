def insertion_sort(bucket):
    """
    Sorts a list (or a 'bucket') in-place using the Insertion Sort algorithm.

    This function is often used as a helper for Bucket Sort because it is
    efficient for sorting the small lists contained within each bucket.

    Args:
        bucket (list): A list of comparable elements to be sorted.

    Returns:
        list: The same list, now sorted.
    """
    # Start from the second element (index 1), as the first element is trivially sorted.
    for i in range(1, len(bucket)):
        # `key` is the current element we want to place in the sorted part of the list.
        key = bucket[i]
        # `j` is the index of the last element in the sorted part (to the left of `key`).
        j = i - 1

        # Move elements of the sorted part (`bucket[0...i-1]`) that are greater
        # than the `key` one position to the right of their current position.
        # This loop continues as long as we haven't reached the beginning of the
        # list and the element at `j` is larger than our `key`.
        while j >= 0 and key < bucket[j]:
            bucket[j + 1] = bucket[j]
            j -= 1
        
        # Place the `key` in the correct position (the "gap") created by the shifting.
        # This position is `j + 1` because the `while` loop stops when `j` is one
        # index to the left of the correct spot.
        bucket[j + 1] = key
        
    return bucket

def bucket_sort(arr):
    """
    The main function to sort an array using the Bucket Sort algorithm.
    """
    if not arr:
        return []

    # 1. Create empty buckets
    # The number of buckets can be chosen based on the data,
    # but a common choice is the length of the input array.
    num_buckets = len(arr)
    buckets = [[] for _ in range(num_buckets)]

    # 2. Distribute input array elements into buckets
    # We use a formula to map each element to a bucket index.
    # For floats between 0 and 1, `int(num_buckets * element)` works well.
    for i in range(len(arr)):
        element = arr[i]
        bucket_index = int(num_buckets * element)
        # Ensure the index is within bounds, especially for the value 1.0
        if bucket_index >= num_buckets:
            bucket_index = num_buckets - 1
        buckets[bucket_index].append(element)

    # 3. Sort each bucket individually
    # We can use a simple sorting algorithm like Insertion Sort,
    # or Python's built-in sorted() for simplicity.
    for i in range(num_buckets):
        # Using the helper function:
        insertion_sort(buckets[i])
        # Alternatively, using Python's built-in sort:
        # buckets[i] = sorted(buckets[i])

    # 4. Concatenate the sorted buckets to get the final result
    sorted_array = []
    for i in range(num_buckets):
        sorted_array.extend(buckets[i])

    return sorted_array

# --- Example Usage ---
if __name__ == "__main__":
    sample_array = [0.42, 0.32, 0.33, 0.52, 0.37, 0.47, 0.51]
    print("Original array:", sample_array)

    sorted_arr = bucket_sort(sample_array)

    print("Sorted array:", sorted_arr)
    # Expected Output: Sorted array: [0.32, 0.33, 0.37, 0.42, 0.47, 0.51, 0.52]

    # Another example with more varied numbers
    sample_array_2 = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68]
    print("\nOriginal array:", sample_array_2)
    sorted_arr_2 = bucket_sort(sample_array_2)
    print("Sorted array:", sorted_arr_2)
    # Expected Output: Sorted array: [0.12, 0.17, 0.21, 0.23, 0.26, 0.39, 0.68, 0.72, 0.78, 0.94]