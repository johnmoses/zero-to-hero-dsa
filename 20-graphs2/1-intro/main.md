# Chapter 20: Graphs II: Components, Cycles, Ordering
## Why this matters
A build system has 1,500 modules, each depending on a few others. Repeatedly searching for a buildable module takes about 1.6 million dependency checks, and a topological sort orders everything in about 4,500 steps.
## Objective
Order tasks with dependencies, and find structure (components and cycles) in a graph.
## Key results
By the end of this chapter you can:
1. Rebuild `topological_sort` from a blank file and explain why reversing the finish order works.
2. Explain why a cycle makes a valid order impossible, and detect one in a directed graph (`3-cycle-detection`).
3. Count connected components with DFS (`2-connected-components`).
4. Say how cycle detection differs between directed and undirected graphs.

Check yourself: run `./run_tests.sh 20-graphs2`; every Tier 1 topic prints its measured numbers.
## Path through the chapter
- [Connected Components](../2-connected-components) — Reference
- [Cycle Detection in Graphs](../3-cycle-detection) — Reference
- [Topological Sort](../4-topological-sorting) — Tier 1 · Topological Sort · measured demo
## Reference: Introduction to Graph Algorithms II

### Introduction
This chapter builds on basic graph concepts to cover advanced topics such as connected components, cycle detection, and topological sorting.

### Details
We explore algorithms to:

- Identify connected components in graphs.  
- Detect cycles in directed and undirected graphs.  
- Perform topological sort for directed acyclic graphs (DAGs).

These algorithms are foundational in graph theory and essential for complex problem-solving.

### Examples
Determining if a graph has cycles helps in deadlock detection and scheduling.

### Key Concepts
- Depth-first search underlies many advanced graph algorithms.  
- Connectedness defines graph structure components.  
- Topological sort orders vertices based on dependencies.

### Summary
Mastering these advanced graph algorithms enables solving a wide range of practical and theoretical problems.
