# 2D DP Patterns

`TIER: 1` · **Pattern:** 2D Dynamic Programming · **Tags:** DP, String

## A real-world problem
A diff tool compares two versions of a **11-line** file. How many lines do they share in the same order? Here: **2**.
**Obvious approach:** try every way to keep or drop lines, recursively. That makes **536,852 calls** for only 11 lines, and each extra line multiplies the work by about 3 or 4.
**Why it breaks:** the same pair of file positions is reached by many different paths, and each path solves it again.
**The tool:** a table where cell (i, j) holds the answer for the first i lines of one version and the first j of the other. A match extends the diagonal, a mismatch takes the better neighbor. That is **144 cells**, one per pair, which grows with the product of the two lengths, not exponentially.
**Same idea elsewhere:** diff and merge tools, DNA sequence alignment, plagiarism detection, version history comparisons.
`python main.py` prints the measured numbers.
## Problem

Length of the longest subsequence common to `text1` and `text2` (keep relative
order, may skip characters).

```
Input:  "abcde", "ace"  -> 3   ("ace")
```

## When to use this pattern

Comparing/aligning two sequences, or a grid with choices in two directions. Signal
words: "two strings", "subsequence/alignment", "paths in a grid", "match / don't
match".

## Key idea

`dp[i][j]` = LCS of the first `i` chars of one string and first `j` of the other.
Match → extend the diagonal `dp[i-1][j-1]+1`; mismatch → `max(dp[i-1][j], dp[i][j-1])`.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
