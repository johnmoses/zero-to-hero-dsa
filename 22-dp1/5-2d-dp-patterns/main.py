"""
2D DP Patterns (Longest Common Subsequence) — rebuild-it-cold walkthrough.

SCENARIO:    A diff tool compares two versions of a file to see how many lines they share in
             the same order (the longest common subsequence). Trying every way to drop lines
             grows exponentially with file length; a table that stores the answer for every
             pair of prefixes needs one step per pair.
PATTERN:     2D Dynamic Programming — dp[i][j] answers a subproblem over two
             dimensions (here: prefixes of two strings). Fill a grid; each cell
             depends on neighbors above/left/diagonal.
WHEN TO USE: comparing/aligning two sequences, or a grid with choices in two
             directions. Signal words: "two strings", "subsequence/alignment",
             "paths in a grid", "match / don't match".

PROBLEM (LCS): length of the longest subsequence common to text1 and text2 (keep
  relative order, may skip characters).
  "abcde","ace" -> 3   ("ace")

KEY IDEA: dp[i][j] = LCS length of the first i chars of text1 and first j of text2.
  If the current chars match, extend the diagonal: dp[i-1][j-1] + 1. If not, drop one
  char from either string and take the better: max(dp[i-1][j], dp[i][j-1]).
"""


def lcs(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]  # row/col 0 = empty-prefix base cases
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1          # chars match -> extend diagonal
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # drop one char, take best
    return dp[m][n]


def scenario_demo():
    """Real-world scenario: how many lines do two versions of a file share in order?"""
    import random
    rng = random.Random(20)
    lines = 11
    old = [rng.randrange(30) for _ in range(lines)]          # each number stands for a line of text
    new = [rng.randrange(30) for _ in range(lines)]
    calls = {"count": 0}

    def shared_recursive(i, j):                              # obvious approach: try every way to drop lines
        calls["count"] += 1
        if i == len(old) or j == len(new):
            return 0
        if old[i] == new[j]:
            return 1 + shared_recursive(i + 1, j + 1)
        return max(shared_recursive(i + 1, j), shared_recursive(i, j + 1))

    answer = shared_recursive(0, 0)
    assert lcs(old, new) == answer                           # same answer
    table_cells = (lines + 1) * (lines + 1)
    assert calls["count"] > 100 * table_cells // 10
    print(f"measured: shared lines = {answer} | recursive calls = {calls['count']:,} | table cells = {table_cells}")
    return {"lines": lines, "shared": answer, "naive": calls["count"], "pattern": table_cells}


if __name__ == "__main__":
    assert lcs("abcde", "ace") == 3     # "ace"
    assert lcs("abc", "abc") == 3       # identical
    assert lcs("abc", "def") == 0       # nothing in common
    assert lcs("", "abc") == 0          # empty string
    assert lcs("bl", "yby") == 1        # single shared char "b"
    assert lcs("abcba", "abcbcba") == 5 # repeated characters
    scenario_demo()
    print("2D DP Patterns: all asserts passed")
