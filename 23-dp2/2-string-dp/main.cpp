// String DP (Edit Distance) — see main.py for the full explanation and the
// PATTERN this teaches (grid DP combining insert/delete/replace from 3 neighbors).

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cassert>

int edit_distance(const std::string& word1, const std::string& word2) {
    int m = static_cast<int>(word1.size());
    int n = static_cast<int>(word2.size());
    std::vector<std::vector<int>> dp(m + 1, std::vector<int>(n + 1, 0));
    for (int i = 0; i <= m; i++) dp[i][0] = i; // delete to reach ""
    for (int j = 0; j <= n; j++) dp[0][j] = j; // insert from ""
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (word1[i - 1] == word2[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1];
            } else {
                dp[i][j] = 1 + std::min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
            }
        }
    }
    return dp[m][n];
}

int main() {
    assert(edit_distance("horse", "ros") == 3);
    assert(edit_distance("intention", "execution") == 5);
    assert(edit_distance("", "abc") == 3);
    assert(edit_distance("abc", "") == 3);
    assert(edit_distance("abc", "abc") == 0);
    assert(edit_distance("a", "b") == 1);
    std::cout << "String DP: all asserts passed" << std::endl;
    return 0;
}
