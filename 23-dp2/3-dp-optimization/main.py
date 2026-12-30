"""
DP Optimization (rolling variables) — rebuild-it-cold walkthrough.

SCENARIO:    Comparing two 2,000-line files with a full table of answers stores about 4 million
             numbers, and comparing two 20,000-line files would need 400 million. Each row of the
             table only depends on the row above it, so two rows are enough: memory drops from
             rows x columns to 2 x columns. The same trick turns Fibonacci from n stored values
             into two.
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


def scenario_demo():
    """Real-world scenario: compare two 2,000-line files without storing the whole table."""
    import random
    rng = random.Random(21)
    m = n = 2000
    old = [rng.randrange(50) for _ in range(m)]
    new = [rng.randrange(50) for _ in range(n)]

    def shared_full_table():                                 # obvious approach: keep every row
        table = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if old[i - 1] == new[j - 1]:
                    table[i][j] = table[i - 1][j - 1] + 1
                else:
                    table[i][j] = max(table[i - 1][j], table[i][j - 1])
        return table[m][n], (m + 1) * (n + 1)

    def shared_two_rows():                                   # optimized: keep only the previous row
        prev = [0] * (n + 1)
        for i in range(1, m + 1):
            cur = [0] * (n + 1)
            for j in range(1, n + 1):
                if old[i - 1] == new[j - 1]:
                    cur[j] = prev[j - 1] + 1
                else:
                    cur[j] = max(prev[j], cur[j - 1])
            prev = cur
        return prev[n], 2 * (n + 1)

    full_answer, full_cells = shared_full_table()
    two_answer, two_cells = shared_two_rows()
    assert full_answer == two_answer                         # same answer
    assert full_cells > 400 * two_cells // 2
    assert fib(50) == 12586269025                            # Fibonacci keeps just two values
    print(f"measured: full table cells stored = {full_cells:,} | two rows = {two_cells:,}")
    return {"lines": m, "shared": full_answer, "naive": full_cells, "pattern": two_cells}


if __name__ == "__main__":
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(10) == 55
    assert fib(20) == 6765
    assert fib(30) == 832040
    scenario_demo()
    print("DP Optimization: all asserts passed")
