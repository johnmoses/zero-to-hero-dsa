// String DP (Edit Distance) — see main.py for the full explanation and the
// PATTERN this teaches (grid DP combining insert/delete/replace from 3 neighbors).

class StringDP {

    static int editDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 0; i <= m; i++) dp[i][0] = i; // delete to reach ""
        for (int j = 0; j <= n; j++) dp[0][j] = j; // insert from ""
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else {
                    dp[i][j] = 1 + Math.min(dp[i - 1][j - 1],
                                   Math.min(dp[i - 1][j], dp[i][j - 1]));
                }
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        assert editDistance("horse", "ros") == 3;
        assert editDistance("intention", "execution") == 5;
        assert editDistance("", "abc") == 3;
        assert editDistance("abc", "") == 3;
        assert editDistance("abc", "abc") == 0;
        assert editDistance("a", "b") == 1;
        System.out.println("String DP: all asserts passed");
    }
}
