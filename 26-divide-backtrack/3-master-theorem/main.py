# No direct code for Master Theorem, but example recursive function (Merge Sort)
# The Master Theorem is used to determine the time complexity of recursive algorithms.
# For Merge Sort, the recurrence relation is T(n) = 2T(n/2) + O(n).
# Using the Master Theorem, we can determine the time complexity to be O(n log n).

def merge_sort(arr):
    # Base case: If the array has 1 or 0 elements, it is already sorted.
    if len(arr) <= 1:
        return arr
    
    # Divide: Split the array into two halves.
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Conquer: Recursively sort the two halves.
    # Combine: Merge the two sorted halves.
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    # Merge the two arrays by comparing elements.
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Append the remaining elements from either array.
    result.extend(left[i:])
    result.extend(right[j:])
    return result

if __name__ == "__main__":
    arr = [5, 2, 4, 6, 1, 3]
    sorted_arr = merge_sort(arr)
    print("Sorted array:", sorted_arr)
