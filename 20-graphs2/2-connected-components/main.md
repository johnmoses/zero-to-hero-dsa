# Connected Components
`TIER: 2` · Reference

## Where you meet this
How many separate friend groups does a network have, or how many islands are on a map? A depth-first search from each unvisited node marks one component at a time.
**Why it matters:** Counting components is one pass over the graph.
**Next:** [Cycle detection](../3-cycle-detection).
## Introduction
Connected components are maximal sets of vertices where each vertex is reachable from any other vertex in the same set.

## Details
- In undirected graphs, connected components are groups of mutually reachable vertices.  
- In directed graphs, strongly connected components have paths both ways between every pair.

DFS or BFS can be used to identify connected components efficiently.

## Examples
Finding connected components aids in network clustering and image segmentation.

## Key Concepts
- DFS explores vertices to identify components.  
- Strong connectivity is bidirectional reachability in directed graphs.  
- Components partition the graph vertices.

## Summary
Identifying connected components reveals graph structure and connectivity.
