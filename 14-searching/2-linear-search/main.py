# Linear Search - Python Example

def linear_search(arr, target):
    # Iterate through the array with index and value.
    for i, val in enumerate(arr):
        # If the current value equals the target, return the index.
        if val == target:
            return i
    # If the target is not found after checking all elements, return -1.
    return -1

arr = [5,3,1,9,7]
print("Index of 9:", linear_search(arr, 9))
