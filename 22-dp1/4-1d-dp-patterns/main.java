// 1D DP Patterns (Climbing Stairs) — see main.py for the full explanation and the
// PATTERN this teaches (dp[i] from earlier entries via a recurrence).

class OneDimensionalDP {

    static int climbStairs(int n) {
        if (n <= 2) return n;
        int[] dp = new int[n + 1];
        dp[1] = 1;
        dp[2] = 2;
        for (int i = 3; i <= n; i++) {
            dp[i] = dp[i - 1] + dp[i - 2];
        }
        return dp[n];
    }

    public static void main(String[] args) {
        assert climbStairs(1) == 1;
        assert climbStairs(2) == 2;
        assert climbStairs(3) == 3;
        assert climbStairs(5) == 8;
        assert climbStairs(10) == 89;
        System.out.println("1D DP Patterns: all asserts passed");
    }
}
