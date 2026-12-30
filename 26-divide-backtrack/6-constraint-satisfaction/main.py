"""
Constraint Satisfaction (Sudoku Solver) — rebuild-it-cold walkthrough.

SCENARIO:    A timetabling tool fills a 9 x 9 grid where each row, column, and 3 x 3 block must
             hold the digits 1 to 9 once (Sudoku). With 51 empty cells there are 9^51 possible
             fillings, so brute force cannot finish. Checking each digit against its row, column,
             and block before placing it prunes almost all of them.
PATTERN:     Backtracking specialized to CSP — fill one variable (empty cell) at a
             time with a value that satisfies all constraints, recurse, and undo if
             the branch dead-ends. Same choose/explore/un-choose skeleton as N-Queens.
WHEN TO USE: assign values to variables under rules (Sudoku, graph coloring, crossword,
             scheduling). Signal words: "fill the grid so each row/col/box...",
             "assign subject to constraints", "satisfy all rules".

PROBLEM (Sudoku): fill a 9x9 grid (0 = empty) so every row, column, and 3x3 box holds
  1..9 exactly once. Solve in place; return True if solvable.

KEY IDEA: find the next empty cell; try digits 1..9; a digit is legal if absent from
  its row, column, and box. Place it and recurse; if the recursion fails, RESET the
  cell (backtrack) and try the next digit. Returning True unwinds the whole stack
  once the last cell is filled.
"""


def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
    box_r, box_c = 3 * (row // 3), 3 * (col // 3)
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if board[r][c] == num:
                return False
    return True


def solve_sudoku(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:          # next unassigned variable
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num  # choose
                        if solve_sudoku(board): # explore
                            return True
                        board[row][col] = 0     # un-choose (backtrack)
                return False                   # no digit fits -> dead end
    return True                                # no empty cell left -> solved


def _is_solved(board):
    """Test helper: every row, column, and box is a permutation of 1..9."""
    full = set(range(1, 10))
    for i in range(9):
        if set(board[i]) != full:
            return False
        if {board[r][i] for r in range(9)} != full:
            return False
    for br in (0, 3, 6):
        for bc in (0, 3, 6):
            box = {board[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3)}
            if box != full:
                return False
    return True


def scenario_demo():
    """Real-world scenario: solve a Sudoku grid with 51 empty cells."""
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
    board = [row[:] for row in puzzle]
    empties = sum(row.count(0) for row in board)

    checks = {"count": 0}
    real_is_valid = is_valid

    def counting_is_valid(*args):
        checks["count"] += 1
        return real_is_valid(*args)

    globals()["is_valid"] = counting_is_valid                # solve_sudoku looks up is_valid at call time
    try:
        assert solve_sudoku(board) is True
    finally:
        globals()["is_valid"] = real_is_valid
    assert _is_solved(board)
    assert all(puzzle[r][c] in (0, board[r][c]) for r in range(9) for c in range(9))   # givens are kept
    brute_force_exponent = len(str(9 ** empties)) - 1        # computed, not run: brute force could never finish
    print(f"measured: empty cells = {empties} | brute-force fillings ~ 10^{brute_force_exponent} (computed) | digit checks made = {checks['count']:,}")
    return {"empties": empties, "naive_exp": brute_force_exponent, "pattern": checks["count"]}


if __name__ == "__main__":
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
    assert solve_sudoku(puzzle) is True
    assert _is_solved(puzzle)                 # solution obeys every constraint
    assert puzzle[0][2] == 4                   # a known filled value in the solution

    # A fully solved grid is reported solved (no empty cells to fill).
    solved = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2], [6, 7, 2, 1, 9, 5, 3, 4, 8], [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3], [4, 2, 6, 8, 5, 3, 7, 9, 1], [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4], [2, 8, 7, 4, 1, 9, 6, 3, 5], [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    assert solve_sudoku([row[:] for row in solved]) is True

    # An unsolvable board that fails FAST: blank (0,0) (whose only legal value is 5),
    # then place a 5 in its column — now (0,0) has no legal digit at all.
    bad = [row[:] for row in solved]
    bad[0][0] = 0
    bad[1][0] = 5
    assert solve_sudoku(bad) is False

    scenario_demo()
    print("Constraint Satisfaction (Sudoku): all asserts passed")
