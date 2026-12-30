# Chapter 21: Graphs III: Weighted Graphs
## Why this matters
A delivery app needs fastest routes across a 2,500-intersection city grid. Re-checking every road until nothing improves takes about 500,000 checks, and Dijkstra needs about 6,000 heap operations. Connecting 300 offices with a minimum spanning tree costs about 15 times less cable than running a cable from head office to each.
## Objective
Pick the right weighted-graph algorithm for the question: Dijkstra, Bellman-Ford, minimum spanning tree, strongly connected components, or bipartite check.
## Key results
By the end of this chapter you can:
1. Given a problem statement, choose among those five algorithms and justify the choice.
2. Rebuild `dijkstra` from a blank file, including the stale-entry guard.
3. Explain why a negative edge breaks Dijkstra, and what a negative cycle means in the currency-arbitrage example of `3-bellman-ford-algorithm`.
4. State the time complexity of each of the five algorithms and the one input condition each depends on.

Check yourself: run `./run_tests.sh 21-graphs3`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Dijkstra's Shortest Path](../2-shortest-path-dijkstra) — Tier 1 · Greedy + Min-Heap (shortest path) · measured demo
- [Bellman-Ford Shortest Path](../3-bellman-ford-algorithm) — Tier 1 · Edge Relaxation (shortest path) · measured demo
- [Minimum Spanning Tree (Prim's)](../4-minimum-spanning-trees) — Tier 1 · Greedy + Min-Heap (MST) · measured demo
- [Strongly Connected Components (Kosaraju's)](../5-strongly-connected-components) — Tier 1 · Two-pass DFS (SCC) · measured demo
- [Bipartite Check (2-coloring)](../6-bipartite-check) — Tier 1 · BFS/DFS 2-coloring · measured demo
## Reference: Shortest Path Algorithms Overview

### Introduction
Shortest path algorithms find the minimum distance or cost path between nodes in graphs. They are central in network routing, mapping, and resource optimization.

### Details
Common algorithms:

- **Dijkstra’s Algorithm:** Works on graphs with non-negative weights.  
- **Bellman-Ford Algorithm:** Handles graphs with negative weights and detects negative cycles.  
- **A* Search:** Uses heuristics for informed pathfinding.

Shortest path computations enable efficient route planning and network analysis.

### Examples
Calculating shortest path from a source node to all others in a weighted graph.

### Key Concepts
- Graph weights represent costs or distances.  
- Algorithms use priority queues or dynamic programming.  
- Negative cycle detection is critical for correctness.

### Summary
Shortest path algorithms are fundamental for optimized traversal and decision-making in weighted graphs.
