# Cumulative Sums - Python Example

def cumulative_count_positive(arr):
    if not arr:
        return []
    
    cum_count = [0] * len(arr)
    
    # Set the initial count for the first element
    cum_count[0] = 1 if arr[0] > 0 else 0
    
    # Iterate and calculate cumulative counts
    for i in range(1, len(arr)):
        cum_count[i] = cum_count[i - 1] + (1 if arr[i] > 0 else 0)
        
    return cum_count

arr = [-1, 4, 2, -3, 5]
count_pos = cumulative_count_positive(arr)
print("Cumulative count of positives:", count_pos)