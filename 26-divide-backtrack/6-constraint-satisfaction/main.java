// Constraint Satisfaction (Sudoku Solver) — Backtracking specialized to a CSP.
// Full PATTERN walkthrough: ../5-backtracking (choose/explore/un-choose). See main.py.

class ConstraintSatisfaction {

    static boolean isValid(int[][] board, int row, int col, int num) {
        for (int i = 0; i < 9; i++) {
            if (board[row][i] == num || board[i][col] == num) return false;
        }
        int boxR = 3 * (row / 3), boxC = 3 * (col / 3);
        for (int r = boxR; r < boxR + 3; r++) {
            for (int c = boxC; c < boxC + 3; c++) {
                if (board[r][c] == num) return false;
            }
        }
        return true;
    }

    static boolean solveSudoku(int[][] board) {
        for (int row = 0; row < 9; row++) {
            for (int col = 0; col < 9; col++) {
                if (board[row][col] == 0) {
                    for (int num = 1; num <= 9; num++) {
                        if (isValid(board, row, col, num)) {
                            board[row][col] = num;          // choose
                            if (solveSudoku(board)) return true; // explore
                            board[row][col] = 0;            // un-choose
                        }
                    }
                    return false;
                }
            }
        }
        return true;
    }

    static boolean isSolved(int[][] board) {
        for (int i = 0; i < 9; i++) {
            boolean[] seenRow = new boolean[10], seenCol = new boolean[10];
            for (int j = 0; j < 9; j++) {
                if (board[i][j] < 1 || seenRow[board[i][j]]) return false;
                seenRow[board[i][j]] = true;
                if (board[j][i] < 1 || seenCol[board[j][i]]) return false;
                seenCol[board[j][i]] = true;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        int[][] puzzle = {
            {5, 3, 0, 0, 7, 0, 0, 0, 0},
            {6, 0, 0, 1, 9, 5, 0, 0, 0},
            {0, 9, 8, 0, 0, 0, 0, 6, 0},
            {8, 0, 0, 0, 6, 0, 0, 0, 3},
            {4, 0, 0, 8, 0, 3, 0, 0, 1},
            {7, 0, 0, 0, 2, 0, 0, 0, 6},
            {0, 6, 0, 0, 0, 0, 2, 8, 0},
            {0, 0, 0, 4, 1, 9, 0, 0, 5},
            {0, 0, 0, 0, 8, 0, 0, 7, 9},
        };
        assert solveSudoku(puzzle);
        assert isSolved(puzzle);
        assert puzzle[0][2] == 4;

        // Unsolvable board that fails fast: blank (0,0) (only legal value is 5),
        // then place a 5 in its column so no digit fits.
        int[][] bad = {
            {0, 3, 4, 6, 7, 8, 9, 1, 2}, {5, 7, 2, 1, 9, 5, 3, 4, 8}, {1, 9, 8, 3, 4, 2, 5, 6, 7},
            {8, 5, 9, 7, 6, 1, 4, 2, 3}, {4, 2, 6, 8, 5, 3, 7, 9, 1}, {7, 1, 3, 9, 2, 4, 8, 5, 6},
            {9, 6, 1, 5, 3, 7, 2, 8, 4}, {2, 8, 7, 4, 1, 9, 6, 3, 5}, {3, 4, 5, 2, 8, 6, 1, 7, 9},
        };
        assert !solveSudoku(bad);

        System.out.println("Constraint Satisfaction (Sudoku): all asserts passed");
    }
}
