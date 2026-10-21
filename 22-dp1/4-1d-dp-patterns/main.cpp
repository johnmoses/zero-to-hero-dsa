// 1D DP Patterns (Climbing Stairs) — see main.py for the full explanation and the
// PATTERN this teaches (dp[i] from earlier entries via a recurrence).

#include <iostream>
#include <vector>
#include <cassert>

int climb_stairs(int n) {
    if (n <= 2) return n;
    std::vector<int> dp(n + 1, 0);
    dp[1] = 1;
    dp[2] = 2;
    for (int i = 3; i <= n; i++) {
        dp[i] = dp[i - 1] + dp[i - 2];
    }
    return dp[n];
}

int main() {
    assert(climb_stairs(1) == 1);
    assert(climb_stairs(2) == 2);
    assert(climb_stairs(3) == 3);
    assert(climb_stairs(5) == 8);
    assert(climb_stairs(10) == 89);
    std::cout << "1D DP Patterns: all asserts passed" << std::endl;
    return 0;
}
