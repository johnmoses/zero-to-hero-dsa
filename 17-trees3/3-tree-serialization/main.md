# Tree Serialization

`TIER: 1` · **Pattern:** Preorder DFS with null markers · **Tags:** Tree, DFS, String

## Problem

`serialize(root) -> string` and `deserialize(string) -> tree` such that
`deserialize(serialize(t))` rebuilds `t`.

```
tree 1(2, 3(4,5))  ->  "1,2,#,#,3,4,#,#,5,#,#,"
```

## When to use this pattern

Persist/transmit a tree, cache a structure. Signal words: "serialize and deserialize
a binary tree".

## Key idea

Preorder writes node, left, right, with `#` for nulls. Decoding consumes tokens in
the same preorder. Recording every null removes sibling ambiguity. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
