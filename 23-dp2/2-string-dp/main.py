"""
String DP (Edit Distance) — rebuild-it-cold walkthrough.

SCENARIO:    A product catalog must find the closest existing title for a new listing. How many
             single-character edits (insert, delete, replace) turn "usb c cable 2m" into
             "usb a cable 3m"? Trying every sequence of edits recursively repeats the same
             title-prefix pairs; a table of prefix pairs solves each pair once.
PATTERN:     2D DP over two strings — a specialization of the grid pattern where each
             cell combines insert/delete/replace costs from its three neighbors.
WHEN TO USE: "minimum operations to turn A into B", fuzzy matching, spell-check,
             diff. Signal words: "edit distance", "min insertions/deletions",
             "transform one string into another".

PROBLEM (edit distance / Levenshtein): fewest single-char insert, delete, or replace
  operations to turn word1 into word2.
  "horse" -> "ros"  = 3     "intention" -> "execution"  = 5

KEY IDEA: dp[i][j] = cost to convert the first i chars of word1 into the first j of
  word2. If the current chars match, cost carries over from the diagonal dp[i-1][j-1].
  Else take 1 + the cheapest of: delete (dp[i-1][j]), insert (dp[i][j-1]), replace
  (dp[i-1][j-1]). Row/col 0 = cost of building from/into an empty string.
"""


def edit_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i   # delete i chars to reach ""
    for j in range(n + 1):
        dp[0][j] = j   # insert j chars from ""
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]            # chars equal -> no new cost
            else:
                dp[i][j] = 1 + min(dp[i - 1][j],       # delete
                                   dp[i][j - 1],       # insert
                                   dp[i - 1][j - 1])   # replace
    return dp[m][n]


def scenario_demo():
    """Real-world scenario: find the closest existing product title to a new listing."""
    typo, word = "usb c cable 2m", "usb a cable 3m"
    calls = {"count": 0}

    def distance_recursive(i, j):                            # obvious approach: try every edit sequence
        calls["count"] += 1
        if i == len(typo):
            return len(word) - j
        if j == len(word):
            return len(typo) - i
        if typo[i] == word[j]:
            return distance_recursive(i + 1, j + 1)
        return 1 + min(distance_recursive(i + 1, j),         # delete
                       distance_recursive(i, j + 1),         # insert
                       distance_recursive(i + 1, j + 1))     # replace

    answer = distance_recursive(0, 0)
    assert edit_distance(typo, word) == answer               # same answer
    cells = (len(typo) + 1) * (len(word) + 1)
    assert calls["count"] > cells
    # Used for catalog matching: pick the closest existing title.
    catalog = ["usb a cable 3m", "usb c cable 1m", "hdmi cable 2m", "usb c charger", "lightning cable 2m"]
    assert min(catalog, key=lambda t: edit_distance(typo, t)) == "usb c cable 1m"
    print(f"measured: edit distance = {answer} | recursive calls = {calls['count']:,} | table cells = {cells}")
    return {"typo": typo, "word": word, "dist": answer, "naive": calls["count"], "pattern": cells}


if __name__ == "__main__":
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "abc") == 3          # pure insertions
    assert edit_distance("abc", "") == 3          # pure deletions
    assert edit_distance("abc", "abc") == 0       # identical
    assert edit_distance("a", "b") == 1           # single replace
    scenario_demo()
    print("String DP: all asserts passed")
