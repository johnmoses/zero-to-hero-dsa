# Matrix Traversal and Search - Python Example

def search_in_matrix(matrix, target):
    """
    Searches for a target value in a matrix where each row and each column is sorted in ascending order.
    """
    # Handle the edge case of an empty matrix or a matrix with empty rows.
    if not matrix or not matrix[0]:
        return (-1, -1)

    # Get the dimensions of the matrix.
    rows = len(matrix)
    cols = len(matrix[0])  # Correctly get the number of columns.

    # Start the search from the top-right corner of the matrix.
    # This is a strategic choice because it allows us to eliminate either a
    # full row or a full column in each comparison.
    r, c = 0, cols - 1

    # Continue searching as long as our pointer is within the matrix bounds.
    while r < rows and c >= 0:
        current_value = matrix[r][c]

        # If the current element is the target, we have found it.
        if current_value == target:
            return (r, c)
        
        # If the current element is greater than the target, it means the target
        # cannot be in the current column (since all elements below are even larger).
        # So, we eliminate the current column by moving one step to the left.
        elif current_value > target:
            c -= 1
            
        # If the current element is less than the target, it means the target
        # cannot be in the current row (since all elements to the left are smaller).
        # So, we eliminate the current row by moving one step down.
        else:
            r += 1
            
    # If the while loop finishes, the target was not found in the matrix.
    return (-1, -1)

# This search algorithm works on a matrix that has two properties:
# 1. Each row is sorted in ascending order from left to right.
# 2. Each column is sorted in ascending order from top to bottom.
matrix = [
    [1, 4, 7, 11],
    [2, 5, 8, 12],
    [3, 6, 9, 16],
    [10, 13, 14, 17]
]

# Example 1: Find a target that exists in the matrix.
print("Target 5 at:", search_in_matrix(matrix, 5))

# Example 2: Try to find a target that does not exist.
print("Target 20 at:", search_in_matrix(matrix, 20))