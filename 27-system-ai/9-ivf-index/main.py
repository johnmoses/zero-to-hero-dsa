"""
IVF (Inverted File Index) — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A semantic search service compares each query with every stored embedding.
             That is fine for 2,000 vectors and not for 200 million: latency grows linearly
             with the collection. An IVF index clusters the vectors once and scans only the few
             clusters nearest the query.
PATTERN:     Partition then probe — cluster the data once, then search only the few
             clusters nearest the query. Approximate nearest neighbor (ANN) search.
WHEN TO USE: exact nearest-neighbor search (compare the query with every vector) is too
             slow, and a small loss in recall is acceptable. Signal words: "vector
             search over millions of embeddings", "semantic search latency", "RAG
             retrieval", "recall vs. latency trade-off".

PROBLEM:     Given N vectors and a query, return the ids of the k closest vectors.
               exact:  scan all N vectors            -> O(N * d), perfect recall
               IVF:    scan only ~N * nprobe / nlist -> much faster, recall < 100%

KEY IDEA:    1. TRAIN: run k-means to find `nlist` centroids.
             2. ADD:   assign each vector to its nearest centroid and store it in that
                       centroid's list (the "inverted list").
             3. QUERY: rank centroids by distance to the query, take the closest
                       `nprobe`, and scan only the vectors in those lists.
             `nprobe` is the dial. nprobe = 1 is fastest and misses neighbors that sit
             just across a cluster boundary. nprobe = nlist is exact search.
             Rule of thumb: nlist ~ sqrt(N); raise nprobe until recall is good enough.

WHERE IT SHOWS UP (AI systems):
             FAISS `IndexIVFFlat`, Milvus and pgvector IVF indexes, and the first stage
             of most large-scale vector retrieval for RAG.

TRADE-OFFS:  Query cost ~ nlist (rank centroids) + (N / nlist) * nprobe (scan lists).
             Memory is the same as flat storage (vectors are stored uncompressed).
             The index goes stale if the data distribution drifts; retrain the centroids.
             To also cut memory, combine with Product Quantization (see ../10-product-quantization).
"""
import random


def squared_distance(a, b):
    # Squared distance preserves the ordering of true distance, so skip the sqrt.
    return sum((x - y) ** 2 for x, y in zip(a, b))


def kmeans(vectors, k, iterations, rng):
    centroids = [list(v) for v in rng.sample(vectors, k)]
    for _ in range(iterations):
        sums = [[0.0] * len(vectors[0]) for _ in range(k)]
        counts = [0] * k
        for v in vectors:
            c = min(range(k), key=lambda i: squared_distance(v, centroids[i]))
            counts[c] += 1
            for d, x in enumerate(v):
                sums[c][d] += x
        for c in range(k):
            if counts[c]:  # keep the old centroid if a cluster ended up empty
                centroids[c] = [s / counts[c] for s in sums[c]]
    return centroids


class IVFIndex:
    def __init__(self, nlist, seed=0):
        self.nlist = nlist
        self.rng = random.Random(seed)
        self.centroids = []
        self.lists = []  # lists[c] holds (id, vector) pairs assigned to centroid c

    def train(self, vectors, iterations=10):
        self.centroids = kmeans(vectors, self.nlist, iterations, self.rng)
        self.lists = [[] for _ in range(self.nlist)]

    def add(self, vectors):
        for vec_id, v in enumerate(vectors):
            nearest = min(range(self.nlist), key=lambda c: squared_distance(v, self.centroids[c]))
            self.lists[nearest].append((vec_id, v))

    def search(self, query, k, nprobe):
        # Step 1: pick the nprobe closest centroids (cheap: only nlist comparisons).
        ranked = sorted(range(self.nlist), key=lambda c: squared_distance(query, self.centroids[c]))
        # Step 2: scan only those lists. `scanned` is the cost we are trying to cut.
        candidates = [pair for c in ranked[:nprobe] for pair in self.lists[c]]
        candidates.sort(key=lambda pair: squared_distance(query, pair[1]))
        return [vec_id for vec_id, _ in candidates[:k]], len(candidates)


def brute_force(vectors, query, k):
    order = sorted(range(len(vectors)), key=lambda i: squared_distance(query, vectors[i]))
    return order[:k]


def make_clustered_data(n, dim, num_clusters, rng):
    centers = [[rng.uniform(0, 10) for _ in range(dim)] for _ in range(num_clusters)]
    def point():
        c = rng.choice(centers)
        return [x + rng.gauss(0, 1.0) for x in c]
    return [point() for _ in range(n)], point


def recall_at_k(index, vectors, queries, k, nprobe):
    hits, scanned_total = 0, 0
    for q in queries:
        approx, scanned = index.search(q, k, nprobe)
        hits += len(set(approx) & set(brute_force(vectors, q, k)))
        scanned_total += scanned
    return hits / (k * len(queries)), scanned_total / len(queries)


def scenario_demo():
    """Real-world scenario: semantic search that does not scan every embedding."""
    rng = random.Random(42)
    vectors, make_point = make_clustered_data(n=2000, dim=8, num_clusters=16, rng=rng)
    queries = [make_point() for _ in range(30)]
    index = IVFIndex(nlist=16)
    index.train(vectors)
    index.add(vectors)
    recall, scanned = recall_at_k(index, vectors, queries, k=10, nprobe=4)
    full_scan = len(vectors)                                 # obvious approach: compare with every vector
    assert recall > 0.9 and scanned < 0.5 * full_scan
    print(f"measured: full scan = {full_scan:,} vectors/query | IVF (nprobe=4) = {scanned:,.0f} vectors/query at recall {recall:.0%}")
    return {"n": full_scan, "naive": full_scan, "pattern": round(scanned), "recall": f"{recall:.0%}"}


if __name__ == "__main__":
    rng = random.Random(42)
    vectors, make_point = make_clustered_data(n=2000, dim=8, num_clusters=16, rng=rng)
    queries = [make_point() for _ in range(30)]

    index = IVFIndex(nlist=16)
    index.train(vectors)
    index.add(vectors)

    # Every vector is stored in exactly one list.
    assert sum(len(lst) for lst in index.lists) == 2000

    # nprobe = nlist visits every list, so it must equal exact search (recall 1.0).
    recall_all, scanned_all = recall_at_k(index, vectors, queries, k=10, nprobe=16)
    assert recall_all == 1.0 and scanned_all == 2000

    # nprobe = 1 scans a small fraction of the data.
    recall_1, scanned_1 = recall_at_k(index, vectors, queries, k=10, nprobe=1)
    assert scanned_1 < 0.35 * 2000, scanned_1

    # nprobe = 4 recovers neighbors across cluster boundaries. Recall rises (or holds)
    # as nprobe grows, and cost rises with it. This is the recall/latency dial.
    recall_4, scanned_4 = recall_at_k(index, vectors, queries, k=10, nprobe=4)
    assert recall_1 <= recall_4 <= recall_all
    assert scanned_1 < scanned_4 < scanned_all
    assert recall_4 > 0.9, recall_4

    # A query equal to a stored vector finds itself first (distance 0).
    ids, _ = index.search(vectors[123], k=1, nprobe=1)
    assert ids == [123]

    scenario_demo()
    print("IVF Index: all asserts passed")
