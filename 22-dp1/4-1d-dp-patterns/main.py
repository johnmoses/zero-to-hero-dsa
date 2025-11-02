# 1D DP Patterns - Python example (Climbing Stairs)

def climb_stairs(n):
    # Base Cases:
    # If n=1, there's 1 way (one 1-step).
    # If n=2, there are 2 ways (two 1-steps or one 2-step).
    if n <= 2:
        return n
    
    # Create a DP table (list) to store the number of ways to reach each step.
    # dp[i] will store the number of ways to reach step 'i'.
    dp = [0] * (n + 1)
    
    # Seed the DP table with our base cases.
    dp[1] = 1
    dp[2] = 2

    # Use tabulation to fill the DP table from step 3 up to n.
    for i in range(3, n + 1):
        # The number of ways to reach step 'i' is the sum of:
        # 1. The number of ways to reach step 'i-1' (and then taking one 1-step).
        # 2. The number of ways to reach step 'i-2' (and then taking one 2-step).
        dp[i] = dp[i - 1] + dp[i - 2]

    # The final answer is the number of ways to reach the nth step.
    return dp[n]

# Example: How many ways to climb 5 stairs?
# dp[1] = 1
# dp[2] = 2
# dp[3] = dp[2] + dp[1] = 2 + 1 = 3
# dp[4] = dp[3] + dp[2] = 3 + 2 = 5
# dp[5] = dp[4] + dp[3] = 5 + 3 = 8
print(climb_stairs(5))  # Output: 8
