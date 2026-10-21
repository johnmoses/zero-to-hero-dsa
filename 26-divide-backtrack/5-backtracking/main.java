// Backtracking (N-Queens) — see main.py for the full explanation and the
// PATTERN this teaches (choose -> recurse -> un-choose, pruning dead branches).

class Backtracking {

    static int solveNQueens(int n) {
        boolean[] cols = new boolean[n];
        boolean[] hills = new boolean[2 * n - 1]; // row - col (+ offset)
        boolean[] dales = new boolean[2 * n - 1]; // row + col
        return backtrack(0, n, cols, hills, dales);
    }

    private static int backtrack(int row, int n, boolean[] cols, boolean[] hills, boolean[] dales) {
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

    public static void main(String[] args) {
        assert solveNQueens(1) == 1;
        assert solveNQueens(2) == 0;
        assert solveNQueens(3) == 0;
        assert solveNQueens(4) == 2;
        assert solveNQueens(5) == 10;
        assert solveNQueens(8) == 92;
        System.out.println("Backtracking (N-Queens): all asserts passed");
    }
}
