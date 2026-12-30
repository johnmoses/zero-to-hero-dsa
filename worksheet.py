# Whiteboard for practice

def search_in_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return(-1,-1)
    rows = len(matrix)
    cols = len(matrix[0])
    r,c = 0, cols - 1
    while r < rows and c >= 0:
        current_value = matrix[r][c]
        if current_value == target:
            return (r,c)
        elif current_value > target:
            c -= 1
        else:
            r += 1
    return (-1,-1)

if __name__ == "__main__":
    print(search_in_matrix(
        [
            [1, 4, 7, 11],
            [2, 5, 8, 12],
            [3, 6, 9, 16],
            [10, 13, 14, 17]
        ], 8))
    print("All test passed")