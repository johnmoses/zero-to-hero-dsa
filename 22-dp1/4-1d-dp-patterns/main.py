"""
1D DP Patterns (Climbing Stairs) — rebuild-it-cold walkthrough.

PATTERN:     1D Dynamic Programming — define dp[i] as the answer for subproblem i,
             write a recurrence linking it to EARLIER entries, fill left to right.
WHEN TO USE: count ways / min cost along a 1-D sequence where each state depends on a
             few previous states. Signal words: "how many ways", "each step you can
             do X or Y", "min/max cost to reach n".

PROBLEM: climbing n stairs taking 1 or 2 steps at a time, how many distinct ways?
  n=2 -> 2 ([1,1],[2])   n=5 -> 8

KEY IDEA: to land on step i you arrived either from i-1 (a 1-step) or i-2 (a 2-step),
  so dp[i] = dp[i-1] + dp[i-2]. That's literally Fibonacci. Each state reuses two
  already-solved subproblems -> O(n).
"""


def climb_stairs(n):
    if n <= 2:
        return n
    dp = [0] * (n + 1)
    dp[1], dp[2] = 1, 2            # base cases: 1 way to step 1, 2 ways to step 2
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]  # arrive from one step below or two below
    return dp[n]


if __name__ == "__main__":
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    print("1D DP Patterns: all asserts passed")
