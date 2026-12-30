# Tree Serialization

`TIER: 1` · **Pattern:** Preorder DFS with null markers · **Tags:** Tree, DFS, String

## A real-world problem
A decision tree must be saved to disk and loaded back exactly. There are **1,430 different binary trees** with the same 8 values.
**Obvious approach:** save only the values in sorted order. **All 1,430 trees produce the same saved list**, so the file cannot tell them apart and the loaded tree can be wrong.
**Why it breaks:** sorted values carry no shape. Two trees with the same values and different structure look identical.
**The tool:** walk in preorder and write a marker (`#`) for every missing child. Each of the **1,430 trees gets its own string**, and reading the string back rebuilds the exact tree.
**Same idea elsewhere:** saving machine-learning decision trees, sending a parse tree over a network, caching a computed tree, storing a file-system snapshot.
`python main.py` prints the measured numbers.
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
