# Bipartite Check (2-coloring)

`TIER: 1` · **Pattern:** BFS/DFS 2-coloring · **Tags:** Graph, BFS

## A real-world problem
**16 players** must be split into two teams, and some pairs must not be on the same team. Is a valid split possible?
**Obvious approach:** try every split. To prove that none exists, that is **32,768 attempts**, and the number doubles with every extra player.
**Why it breaks:** the check never uses the conflicts to rule things out. One conflict between two players already forces them onto opposite teams, which settles a lot at once.
**The tool:** color a player with one team color and every conflicting player with the other. If a conflict ever joins two players of the same color, no split exists (an odd cycle). That is **50 steps**.
**Same idea elsewhere:** assigning exam slots, deciding whether a graph has an odd cycle, matching in two-sided markets, splitting a circuit's wires into two layers.
`python main.py` prints the measured numbers.
## Problem

Return `True` iff the undirected graph can be 2-colored (no edge joins same-colored
nodes).

```
square 0-1-2-3-0  -> True        triangle 0-1-2-0  -> False
```

## When to use this pattern

"Split into two groups with all conflicts across groups." Signal words: team/side
assignment, conflict graphs, "possible bipartition", "no odd cycle".

## Key idea

BFS from each uncolored node, coloring neighbors the opposite color. A neighbor
already colored the same as the current node means an edge joins equal colors — not
bipartite. See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
