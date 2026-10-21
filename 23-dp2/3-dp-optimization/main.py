"""
DP Optimization (rolling variables) — rebuild-it-cold walkthrough.

PATTERN:     Space-optimized DP — when dp[i] only depends on a FIXED window of recent
             states, throw away the full table and keep just those few values.
WHEN TO USE: any 1D DP whose recurrence reaches back a constant number of steps
             (Fibonacci, climbing stairs, house robber, max subarray). Signal: "O(n)
             DP but O(1) extra space", "optimize the memory of your DP".

PROBLEM: compute the nth Fibonacci number, O(1) space.
  fib(0)=0, fib(1)=1, fib(10)=55

KEY IDEA: the full table dp[i] = dp[i-1] + dp[i-2] only ever reads the last two
  entries, so storing the whole array wastes O(n) memory. Keep two rolling variables
  (prev, curr) and slide them forward each step -> O(1) space, same O(n) time. This
  "keep only the window you still need" move generalizes to any short-memory DP.
"""


def fib(n):
    if n <= 1:
        return n
    prev, curr = 0, 1              # fib(0), fib(1): the only states we ever need
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr  # slide the two-wide window forward
    return curr


if __name__ == "__main__":
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(10) == 55
    assert fib(20) == 6765
    assert fib(30) == 832040
    print("DP Optimization: all asserts passed")
