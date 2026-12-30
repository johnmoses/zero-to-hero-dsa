# k-d Tree
`TIER: 1` · **Pattern:** Spatial partitioning with pruning ·
**Tags:** Geometry, Tree, Nearest Neighbor
## Problem
Given `n` points and a query point, return the nearest stored point.
**Example**
```
points = [(2,3),(5,4),(9,6),(4,7),(8,1),(7,2)]
nearest(build(points), (9,2)) -> (8,1)
```
## When to use this pattern
Nearest-neighbor or range queries over low-dimensional points: geospatial lookup, collision detection. Not for embeddings with hundreds of dimensions.
## Key idea
Split at the median on one axis at a time. On a query, go toward it first, then visit the far side only if the splitting plane is closer than the best distance so far. In 20 dimensions that pruning mostly fails, which the test measures.
## Solution
Full walkthrough, why-commented code, and annotated tests live in
[`main.py`](./main.py):
```sh
python main.py
```
Related: [`../9-ivf-index`](../9-ivf-index) and [`../11-hnsw`](../11-hnsw) for high dimensions. See [`../../PATTERNS.md`](../../PATTERNS.md).
