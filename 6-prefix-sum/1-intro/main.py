# Prefix Sum - Python Example

def prefix_sum(arr):
    if not arr:
        return []
    # Initialize a new list for the prefix sums to avoid modifying the input list.
    prefix = [0] * len(arr)
    prefix[0] = arr[0]
    for i in range(1, len(arr)):
        prefix[i] = prefix[i-1] + arr[i]
    return prefix

arr = [1, 2, 3, 4]
prefix = prefix_sum(arr)
print("Prefix sum array:", prefix)

# Sum of range 1 to 3 (elements at indices 1, 2, 3):
# The sum of elements from index i to j is calculated as prefix[j] - prefix[i-1].
# For the range 1 to 3, this is prefix[3] - prefix[1-1] = prefix[3] - prefix[0].
result = prefix[3] - prefix[0]
print("Sum from index 1 to 3:", result)