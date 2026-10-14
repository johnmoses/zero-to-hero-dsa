# Classic Divide and Conquer - Python examples

# Binary Search
def binary_search(arr, target):
    """
    Performs a binary search on a sorted array to find the index of a target element.
    This is a classic divide and conquer algorithm.
    """
    left, right = 0, len(arr) - 1
    
    # Loop until the search space is exhausted
    while left <= right:
        # Find the middle of the current search space
        mid = (left + right) // 2
        
        # Check if the middle element is the target
        if arr[mid] == target:
            return mid
        # If the target is greater, search the right half
        elif arr[mid] < target:
            left = mid + 1
        # If the target is smaller, search the left half
        else:
            right = mid - 1
            
    # Return -1 if the target is not found
    return -1

# Example usage
if __name__ == "__main__":
    arr = [1, 3, 5, 7, 9, 11, 13]
    target = 7
    print(f"Index of {target}:", binary_search(arr, target))
