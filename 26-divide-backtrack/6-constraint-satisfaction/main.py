# Constraint Satisfaction - Python example (Sudoku solver)

def is_valid(board, row, col, num):
    """
    Checks if it's valid to place a number in a given cell.
    A move is valid if the number is not already present in the current row, column, or 3x3 subgrid.
    """
    # Check if the number is already in the current row or column
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
            
    # Check if the number is in the 3x3 subgrid
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if board[r][c] == num:
                return False
                
    return True

def solve_sudoku(board):
    """
    Solves a Sudoku puzzle using a backtracking algorithm.
    """
    # Iterate through each cell of the board
    for row in range(9):
        for col in range(9):
            # Find an empty cell (represented by 0)
            if board[row][col] == 0:
                # Try placing numbers from 1 to 9
                for num in range(1, 10):
                    # If the number is valid in the current position
                    if is_valid(board, row, col, num):
                        # Place the number
                        board[row][col] = num
                        
                        # Recursively try to solve the rest of the puzzle
                        if solve_sudoku(board):
                            return True
                        
                        # If the recursive call fails, backtrack and reset the cell
                        board[row][col] = 0
                # If no number can be placed in this cell, return False to trigger backtracking
                return False
    # If all cells are filled, the puzzle is solved
    return True

if __name__ == "__main__":
    # A sample Sudoku puzzle (0 represents empty cells)
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]

    # Attempt to solve the puzzle
    if solve_sudoku(puzzle):
        # Print the solved puzzle
        for row in puzzle:
            print(row)
    else:
        print("No solution exists")
