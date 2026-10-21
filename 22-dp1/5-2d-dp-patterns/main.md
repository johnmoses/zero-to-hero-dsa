# 2D DP Patterns

`TIER: 1` · **Pattern:** 2D Dynamic Programming · **Tags:** DP, String
**See also:** [LeetCode 1143 — Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)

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
