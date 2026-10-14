# Divide and Conquer - Python example (Merge Sort)

def merge_sort(arr):
    # Base case: If the array has 1 or 0 elements, it is already sorted
    if len(arr) <= 1:
        return arr
    
    # Divide the array into two halves
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Conquer by merging the sorted halves
    return merge(left, right)

def merge(left, right):
    merged = []
    i = j = 0
    
    # Compare elements from left and right arrays and merge them in sorted order
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            
    # Append any remaining elements from the left or right arrays
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged

if __name__ == "__main__":
    array = [38, 27, 43, 3, 9, 82, 10]
    print("Sorted array:", merge_sort(array))
