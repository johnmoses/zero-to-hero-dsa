# String DP (Edit Distance)

`TIER: 1` · **Pattern:** 2D DP over two strings · **Tags:** DP, String

## A real-world problem
A catalog must find the closest existing title for a new listing. How many single-character edits (insert, delete, replace) separate **"usb c cable 2m"** from **"usb a cable 3m"**? Here: **2**.
**Obvious approach:** try every sequence of edits recursively. That makes **570,540 calls** for two 14-character titles, and it grows exponentially with title length.
**Why it breaks:** different edit sequences reach the same pair of title prefixes, and each one is solved again from scratch.
**The tool:** a table where cell (i, j) is the edit distance between the first i letters of one word and the first j of the other. That is **225 cells**. Run it against each catalog title and pick the closest.
**Same idea elsewhere:** spell checkers, fuzzy search, DNA sequence comparison, deduplicating near-identical records.
`python main.py` prints the measured numbers.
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
