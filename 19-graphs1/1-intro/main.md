# Chapter 19: Graphs I: Representation and Traversal
## Why this matters
A network has 14 tiers with 2 redundant routers each. The fewest hops from entry to exit is found by trying all 16,384 paths, or by BFS, which touches 30 nodes. When one service fails, finding everything that depends on it takes about 4 million checks by rescanning and 3,999 visits with DFS.
## Objective
Model relationships as graphs and traverse them with DFS and BFS.
## Key results
By the end of this chapter you can:
1. Choose between an adjacency list and an adjacency matrix for a graph with 100,000 nodes and about 500,000 edges, and justify it with memory (`3-graph-representations`).
2. Rebuild `dfs` and `bfs_distances` from blank files.
3. Explain why BFS gives shortest paths in an unweighted graph and DFS does not.
4. From a problem statement, decide between BFS ("fewest steps") and DFS ("reachable", "all possibilities") using the signal words in `PATTERNS.md`.

Check yourself: run `./run_tests.sh 19-graphs1`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Graph Types](../2-graph-types) — Reference
- [Graph Representations](../3-graph-representations) — Reference
- [Depth-First Search (DFS)](../4-dfs) — Tier 1 · DFS / Backtracking · measured demo
- [Breadth-First Search (BFS)](../5-bfs) — Tier 1 · BFS (shortest path, unweighted) · measured demo
## Reference: Introduction to Graphs

### Introduction
Graphs are abstract data structures consisting of nodes (vertices) connected by edges. They model pairwise relationships.

### Details
Graphs can be directed or undirected, weighted or unweighted, and may contain cycles.

Applications include social networks, maps, recommendation systems, and scheduling.

### Paths

Paths are a sequence of nodes for moving around the graph. They can also be described as a sequence of edges that allows
one vertex to be reached from another vertex in a graph.

A graph is said to be `connected` if there is a path from
each vertex to every other vertex.

A graph is also said to be `complete` if there is an edge from each vertex to every other vertex

### Examples
A social network can be modeled as a graph connecting users.

### Key Concepts
- Vertices, also called nodes represent entities 
- Edges, also called arcs represent relationships.  
- Directed graphs have edge direction; undirected do not.  
- Graph representations include adjacency lists and matrices.

### Summary
Graphs are versatile structures that represent complex relationships and form the basis of many algorithms.
