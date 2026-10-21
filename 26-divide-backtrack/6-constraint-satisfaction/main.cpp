// Constraint Satisfaction (Sudoku Solver) — Backtracking specialized to a CSP.
// Full PATTERN walkthrough: ../5-backtracking (choose/explore/un-choose). See main.py.

#include <iostream>
#include <array>
#include <cassert>

using Board = std::array<std::array<int, 9>, 9>;

bool is_valid(const Board& board, int row, int col, int num) {
    for (int i = 0; i < 9; i++) {
        if (board[row][i] == num || board[i][col] == num) return false;
    }
    int box_r = 3 * (row / 3), box_c = 3 * (col / 3);
    for (int r = box_r; r < box_r + 3; r++) {
        for (int c = box_c; c < box_c + 3; c++) {
            if (board[r][c] == num) return false;
        }
    }
    return true;
}

bool solve_sudoku(Board& board) {
    for (int row = 0; row < 9; row++) {
        for (int col = 0; col < 9; col++) {
            if (board[row][col] == 0) {
                for (int num = 1; num <= 9; num++) {
                    if (is_valid(board, row, col, num)) {
                        board[row][col] = num;          // choose
                        if (solve_sudoku(board)) return true; // explore
                        board[row][col] = 0;            // un-choose
                    }
                }
                return false;
            }
        }
    }
    return true;
}

bool is_solved(const Board& board) {
    for (int i = 0; i < 9; i++) {
        bool seen_row[10] = {false}, seen_col[10] = {false};
        for (int j = 0; j < 9; j++) {
            int rv = board[i][j], cv = board[j][i];
            if (rv < 1 || seen_row[rv]) return false; seen_row[rv] = true;
            if (cv < 1 || seen_col[cv]) return false; seen_col[cv] = true;
        }
    }
    return true;
}

int main() {
    Board puzzle = {{
        {5, 3, 0, 0, 7, 0, 0, 0, 0},
        {6, 0, 0, 1, 9, 5, 0, 0, 0},
        {0, 9, 8, 0, 0, 0, 0, 6, 0},
        {8, 0, 0, 0, 6, 0, 0, 0, 3},
        {4, 0, 0, 8, 0, 3, 0, 0, 1},
        {7, 0, 0, 0, 2, 0, 0, 0, 6},
        {0, 6, 0, 0, 0, 0, 2, 8, 0},
        {0, 0, 0, 4, 1, 9, 0, 0, 5},
        {0, 0, 0, 0, 8, 0, 0, 7, 9},
    }};
    assert(solve_sudoku(puzzle));
    assert(is_solved(puzzle));
    assert(puzzle[0][2] == 4);

    // Unsolvable board that fails fast: blank (0,0) (only legal value is 5),
    // then place a 5 in its column so no digit fits.
    Board bad = {{
        {0, 3, 4, 6, 7, 8, 9, 1, 2}, {5, 7, 2, 1, 9, 5, 3, 4, 8}, {1, 9, 8, 3, 4, 2, 5, 6, 7},
        {8, 5, 9, 7, 6, 1, 4, 2, 3}, {4, 2, 6, 8, 5, 3, 7, 9, 1}, {7, 1, 3, 9, 2, 4, 8, 5, 6},
        {9, 6, 1, 5, 3, 7, 2, 8, 4}, {2, 8, 7, 4, 1, 9, 6, 3, 5}, {3, 4, 5, 2, 8, 6, 1, 7, 9},
    }};
    assert(!solve_sudoku(bad));

    std::cout << "Constraint Satisfaction (Sudoku): all asserts passed" << std::endl;
    return 0;
}
