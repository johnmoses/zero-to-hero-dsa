// 2D DP Patterns (Longest Common Subsequence) — see main.py for the full
// explanation and the PATTERN this teaches (a grid; cells from above/left/diagonal).

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cassert>

int lcs(const std::string& text1, const std::string& text2) {
    int m = static_cast<int>(text1.size());
    int n = static_cast<int>(text2.size());
    std::vector<std::vector<int>> dp(m + 1, std::vector<int>(n + 1, 0));
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (text1[i - 1] == text2[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1] + 1;              // match -> extend diagonal
            } else {
                dp[i][j] = std::max(dp[i - 1][j], dp[i][j - 1]); // drop one, take best
            }
        }
    }
    return dp[m][n];
}

int main() {
    assert(lcs("abcde", "ace") == 3);
    assert(lcs("abc", "abc") == 3);
    assert(lcs("abc", "def") == 0);
    assert(lcs("", "abc") == 0);
    assert(lcs("bl", "yby") == 1);
    assert(lcs("abcba", "abcbcba") == 5);
    std::cout << "2D DP Patterns: all asserts passed" << std::endl;
    return 0;
}
