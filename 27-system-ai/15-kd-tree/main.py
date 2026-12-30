"""
k-d Tree (spatial index) — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A delivery app finds the nearest of 5,000 stores to a customer. Measuring the
             distance to every store costs 5,000 computations per request; a k-d tree discards
             whole regions of the map and checks a few dozen stores.
PATTERN:     Spatial partitioning with pruning — split space by one coordinate at a time, and
             skip whole regions that cannot contain anything closer than the best found so far.
WHEN TO USE: nearest-neighbor or range queries over low-dimensional points (about 2 to 10
             dimensions). Signal words: "nearest store/driver/point", "points in a
             rectangle", "geospatial lookup", "collision detection". Quadtrees and geohashes
             solve the same 2D problem with grids instead of a binary tree.
             For hundreds of dimensions (embeddings) it stops helping; use IVF or HNSW.

PROBLEM:     Given n points and a query point, return the nearest stored point.
               points = [(2,3), (5,4), (9,6), (4,7), (8,1), (7,2)], query (9,2) -> (8,1)

KEY IDEA:    Build: pick an axis (cycle x, y, x, y...), split at the MEDIAN point on that axis,
             and recurse on the two halves. The tree is balanced, so depth is O(log n).
             Query: walk down toward the query to find a good first candidate. On the way back
             up, only visit the far side if the splitting plane is CLOSER to the query than
             the best distance so far, since otherwise nothing there can win.
             That pruning test is the whole algorithm.

TRADE-OFFS:  Build O(n log n). Query about O(log n) in low dimensions. In high dimensions the
             splitting plane is almost always closer than the best distance, so nothing gets
             pruned and the search degrades to a full scan (the "curse of dimensionality").
             The test below measures both cases.
"""
import random


def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


class Node:
    def __init__(self, point, axis, left, right):
        self.point, self.axis, self.left, self.right = point, axis, left, right


def build(points, depth=0):
    if not points:
        return None
    axis = depth % len(points[0])
    points = sorted(points, key=lambda p: p[axis])
    mid = len(points) // 2          # the median keeps the tree balanced
    return Node(points[mid], axis, build(points[:mid], depth + 1), build(points[mid + 1:], depth + 1))


def nearest(root, query):
    best = {"point": None, "dist": float("inf"), "visited": 0}

    def visit(node):
        if node is None:
            return
        best["visited"] += 1
        d = squared_distance(query, node.point)
        if d < best["dist"]:
            best["point"], best["dist"] = node.point, d
        diff = query[node.axis] - node.point[node.axis]
        near, far = (node.left, node.right) if diff < 0 else (node.right, node.left)
        visit(near)                       # go toward the query first
        if diff * diff < best["dist"]:    # prune: is the splitting plane closer than our best?
            visit(far)

    visit(root)
    return best["point"], best["visited"]


def scenario_demo():
    """Real-world scenario: find the nearest store among 5,000."""
    rng = random.Random(34)
    stores = [(rng.random() * 100, rng.random() * 100) for _ in range(5000)]
    tree = build(stores)
    visited_total, queries = 0, 200
    for _ in range(queries):
        customer = (rng.random() * 100, rng.random() * 100)
        found, visited = nearest(tree, customer)
        assert found == min(stores, key=lambda s: squared_distance(customer, s))   # same answer
        visited_total += visited
    per_query = visited_total / queries
    assert per_query < 0.05 * len(stores)
    print(f"measured: scan = {len(stores):,} distances/query | k-d tree = {per_query:,.0f} nodes/query")
    return {"n": len(stores), "naive": len(stores), "pattern": round(per_query)}


if __name__ == "__main__":
    # The worked example from the docstring.
    pts = [(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)]
    root = build(pts)
    assert nearest(root, (9, 2))[0] == (8, 1)
    assert nearest(root, (2, 3))[0] == (2, 3)       # exact hit
    assert nearest(build([(1, 1)]), (5, 5))[0] == (1, 1)   # single point

    rng = random.Random(11)
    n = 2000

    def average_visited(dim):
        points = [tuple(rng.random() for _ in range(dim)) for _ in range(n)]
        tree = build(points)
        total = 0
        for _ in range(50):
            q = tuple(rng.random() for _ in range(dim))
            found, visited = nearest(tree, q)
            # Always correct: pruning never discards the true nearest neighbor.
            assert found == min(points, key=lambda p: squared_distance(q, p))
            total += visited
        return total / 50

    low = average_visited(2)
    high = average_visited(20)
    # In 2D the search touches a tiny fraction of the 2,000 nodes.
    assert low < 0.05 * n, low
    # In 20D pruning mostly fails and it touches most of them.
    assert high > 0.5 * n, high

    scenario_demo()
    print("k-d Tree: all asserts passed")
