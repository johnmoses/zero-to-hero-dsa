# Trie (Prefix Tree)

`TIER: 1` · **Pattern:** Trie / Prefix Tree · **Tags:** Tree, String

## A real-world problem
A search box checks, after every keystroke, whether any of **50,000 product names** starts with what has been typed so far.
**Obvious approach:** scan the names with `startswith`. For a prefix that matches nothing, that is a full pass every keystroke: **200,000 checks** for four keystrokes.
**Why it breaks:** every name that does not share the first letter is still examined again and again, and names with the same first letters repeat the same character comparisons.
**The tool:** store the names in a trie, one node per shared prefix. A lookup follows one path, one hop per typed character: **at most 10 hops** for four keystrokes. Building the trie is a one-time cost of **374,477 steps**, paid back after a few queries.
**Same idea elsewhere:** autocomplete, spell-check dictionaries, IP routing tables (longest prefix match), and constrained decoding in language models.
`python main.py` prints the measured numbers.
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
