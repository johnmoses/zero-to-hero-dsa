// Backtracking (N-Queens) — see main.py for the full explanation and the
// PATTERN this teaches (choose -> recurse -> un-choose, pruning dead branches).

#include <iostream>
#include <vector>
#include <cassert>

int backtrack(int row, int n, std::vector<bool>& cols,
              std::vector<bool>& hills, std::vector<bool>& dales) {
    if (row == n) return 1;
    int count = 0;
    for (int col = 0; col < n; col++) {
        int h = row - col + n - 1, d = row + col;
        if (cols[col] || hills[h] || dales[d]) continue; // attacked -> prune
        cols[col] = hills[h] = dales[d] = true;          // choose
        count += backtrack(row + 1, n, cols, hills, dales); // explore
        cols[col] = hills[h] = dales[d] = false;         // un-choose
    }
    return count;
}

int solve_n_queens(int n) {
    std::vector<bool> cols(n, false);
    std::vector<bool> hills(2 * n - 1, false);
    std::vector<bool> dales(2 * n - 1, false);
    return backtrack(0, n, cols, hills, dales);
}

int main() {
    assert(solve_n_queens(1) == 1);
    assert(solve_n_queens(2) == 0);
    assert(solve_n_queens(3) == 0);
    assert(solve_n_queens(4) == 2);
    assert(solve_n_queens(5) == 10);
    assert(solve_n_queens(8) == 92);
    std::cout << "Backtracking (N-Queens): all asserts passed" << std::endl;
    return 0;
}
