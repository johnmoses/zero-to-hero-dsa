# Advanced DP Intro - Python example
# Simple example showing DP applied to strings (Longest Palindromic Subsequence)

def longest_palindromic_subseq(s):
    n = len(s)
    # Create a 2D array to store the lengths of palindromic subsequences.
    dp = [[0]*n for _ in range(n)]

    # Iterate through the string from the end to the beginning.
    for i in range(n-1, -1, -1):
        # The longest palindromic subsequence of a single character is 1.
        dp[i][i] = 1
        # Iterate from the character after i to the end of the string.
        for j in range(i+1, n):
            # If the characters at i and j are the same...
            if s[i] == s[j]:
                # ...the length of the palindromic subsequence is 2 plus the length of the palindromic subsequence between i+1 and j-1.
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                # ...otherwise, the length is the maximum of the palindromic subsequence ending at j or starting at i.
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    # Return the length of the longest palindromic subsequence in the entire string.
    return dp[0][n-1]

if __name__ == "__main__":
    s = "bbbab"
    print(longest_palindromic_subseq(s))  # Output: 4