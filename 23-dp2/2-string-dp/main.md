# String DP (Edit Distance)

`TIER: 1` · **Pattern:** 2D DP over two strings · **Tags:** DP, String
**See also:** [LeetCode 72 — Edit Distance](https://leetcode.com/problems/edit-distance/)

## Problem

Fewest single-character insert, delete, or replace operations to turn `word1` into
`word2` (Levenshtein distance).

```
"horse" -> "ros"            = 3
"intention" -> "execution"  = 5
```

## When to use this pattern

"Minimum operations to turn A into B", fuzzy matching, spell-check, diff. Signal
words: "edit distance", "min insertions/deletions", "transform one string".

## Key idea

`dp[i][j]` = cost to convert the first `i` chars of `word1` into the first `j` of
`word2`. Match → carry the diagonal; mismatch → `1 + min(delete, insert, replace)`.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
