# Backtracking - Python example (N-Queens)

def solve_n_queens(n):
    """
    Solves the N-Queens problem using a backtracking algorithm.
    The goal is to place N queens on an N x N chessboard so that no two queens threaten each other.
    """
    
    def is_not_under_attack(row, col):
        """Check if a queen can be placed at (row, col) without being attacked."""
        # Check column, hill diagonal, and dale diagonal
        return not (cols[col] or hills[row - col] or dales[row + col])

    def place_queen(row, col):
        """Place a queen and update the board state."""
        queens.add((row, col))
        cols[col] = 1
        hills[row - col] = 1
        dales[row + col] = 1

    def remove_queen(row, col):
        """Remove a queen and revert the board state (backtrack)."""
        queens.remove((row, col))
        cols[col] = 0
        hills[row - col] = 0
        dales[row + col] = 0

    def backtrack(row=0):
        """
        The main recursive function to place queens row by row.
        """
        # Iterate through each column in the current row
        for col in range(n):
            # If the current position is safe
            if is_not_under_attack(row, col):
                # Place a queen at the current position
                place_queen(row, col)
                
                # If all queens are placed, we found a solution
                if row + 1 == n:
                    solutions.append(list(queens))
                # Otherwise, move to the next row
                else:
                    backtrack(row + 1)
                
                # Backtrack: remove the queen to explore other possibilities
                remove_queen(row, col)

    # Arrays to keep track of occupied columns and diagonals
    cols = [0] * n
    hills = [0] * (2 * n - 1)  # "hill" diagonals (row - col)
    dales =  [0] * (2 * n - 1)  # "dale" diagonals (row + col)
    
    queens = set()
    solutions = []
    
    # Start the backtracking process from the first row
    backtrack()
    return solutions

if __name__ == "__main__":
    n = 4
    solutions = solve_n_queens(n)
    print(f"Number of solutions for {n}-Queens:", len(solutions))
