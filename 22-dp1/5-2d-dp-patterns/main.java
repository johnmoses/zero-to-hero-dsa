// 2D DP Patterns (Longest Common Subsequence) — see main.py for the full
// explanation and the PATTERN this teaches (a grid; cells from above/left/diagonal).

class TwoDimensionalDP {

    static int lcs(String text1, String text2) {
        int m = text1.length(), n = text2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1.charAt(i - 1) == text2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;        // match -> extend diagonal
                } else {
                    dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]); // drop one, take best
                }
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        assert lcs("abcde", "ace") == 3;
        assert lcs("abc", "abc") == 3;
        assert lcs("abc", "def") == 0;
        assert lcs("", "abc") == 0;
        assert lcs("bl", "yby") == 1;
        assert lcs("abcba", "abcbcba") == 5;
        System.out.println("2D DP Patterns: all asserts passed");
    }
}
