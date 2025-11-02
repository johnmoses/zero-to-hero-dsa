# 2D DP Patterns - Python example (Longest Common Subsequence)

def lcs(text1, text2):
    # Get the lengths of the two strings.
    m, n = len(text1), len(text2)
    
    # Create a 2D DP table. dp[i][j] will store the length of the LCS
    # of text1's prefix of length i (text1[:i]) and text2's prefix of length j (text2[:j]).
    # The table is (m+1)x(n+1) to handle empty string base cases easily.
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Iterate through the strings to fill the DP table from top-left to bottom-right.
    # We start from 1 because the 0th row/column represent empty strings and are already 0.
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            # Case 1: The characters at the current positions match.
            # Note: We use i-1 and j-1 for string indices because our DP table is 1-indexed.
            if text1[i-1] == text2[j-1]:
                # The LCS is 1 character longer than the LCS of the strings without these characters.
                dp[i][j] = dp[i-1][j-1] + 1
            # Case 2: The characters do not match.
            else:
                # The LCS is the maximum of the LCS found by either:
                # 1. Excluding the current character of text1 (dp[i-1][j])
                # 2. Excluding the current character of text2 (dp[i][j-1])
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # The bottom-right cell of the table contains the LCS length for the entire strings.
    return dp[m][n]

if __name__ == "__main__":
    s1 = "abcde"
    s2 = "ace"
    # The LCS is "ace", so the length is 3.
    print(lcs(s1, s2))  # Output: 3
