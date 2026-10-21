# Trie (Prefix Tree)

`TIER: 1` · **Pattern:** Trie / Prefix Tree · **Tags:** Tree, String
**See also:** [LeetCode 208 — Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/)

## Problem

Support `insert(word)`, `search(word)` (exact word present?), and
`starts_with(prefix)`.

```
insert "apple"; search "apple" -> True; search "app" -> False; starts_with "app" -> True
```

## When to use this pattern

Autocomplete, prefix search, dictionary/spell-check, "words starting with...", word
games. Signal: many strings + prefix queries.

## Key idea

Each node's children are the next possible characters; words sharing a prefix share a
path. An `is_end` flag separates stored words from mere prefixes. Ops cost O(word
length), independent of dictionary size. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
