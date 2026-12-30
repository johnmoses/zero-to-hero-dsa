# k-d Tree
`TIER: 1` · **Pattern:** Spatial partitioning with pruning ·
**Tags:** Geometry, Tree, Nearest Neighbor
## A real-world problem
A delivery app has **5,000 stores** and must find the one nearest to each customer's location.
**Obvious approach:** measure the distance to every store: **5,000 distances per request**.
**Why it breaks:** stores on the other side of the city cannot be the nearest, yet they are measured too.
**The tool:** a k-d tree splits the map at the median, one axis at a time. A query goes to the customer's side first and visits the far side only if the splitting line is closer than the best store found. That is about **19 nodes per request**. This only works in low dimensions; with hundreds of dimensions use IVF or HNSW.
**Same idea elsewhere:** nearest hospital or charger, collision detection in games, range queries on map data, spatial joins in databases.
`python main.py` prints the measured numbers.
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
