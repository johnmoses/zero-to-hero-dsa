# Graph Representations
`TIER: 2` · Reference

## Where you meet this
A social network has 100,000 users and about 500,000 friendships. An adjacency matrix needs 100,000 x 100,000 = 10 billion cells. An adjacency list stores about 1 million entries, because each friendship is listed twice.
**Why it matters:** For sparse graphs, which is most real graphs, the list is the practical choice.
**Next:** [DFS](../4-dfs) and [BFS](../5-bfs).
## Introduction
Graphs can be represented in various ways for efficient access and algorithms.

## Details
- **Adjacency Matrix:** NxN matrix with 1 or weight indicating edges. Efficient for dense graphs.  
- **Adjacency List:** List or map of neighbors for each vertex. Efficient for sparse graphs.

Representation choice affects space complexity and algorithm performance.

## Examples
Adjacency lists suit large sparse graphs.

## Key Concepts
- Matrix gives O(1) edge check but uses more space.  
- Lists reduce space at cost of O(degree) edge check.  
- Weighted graphs store weights in place of 1.

## Summary
Selecting suitable representation is crucial for efficient graph processing.
