"""
Product Quantization (PQ) — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A vector database stores 100 million 16-dimensional float vectors. As float32 that
             is 6.4 GB; as 6-byte product-quantization codes it is 600 MB, at the price of
             approximate distances that an exact re-rank of a short list mostly repairs.
PATTERN:     Lossy compression with lookup tables — split each vector into pieces, replace
             each piece by the id of its nearest codebook entry, and compute distances
             from small precomputed tables instead of from the full vectors.
WHEN TO USE: the vectors do not fit in memory (or memory bandwidth is the bottleneck)
             and approximate distances are acceptable. Signal words: "billions of
             embeddings", "index too big for RAM", "reduce memory 16-64x".

PROBLEM:     Compress d-dimensional float vectors to a few bytes each and still rank
             neighbors well.
               d = 16 floats (64 bytes as float32)  ->  m = 8 codes of 6 bits = 6 bytes

KEY IDEA:    1. SPLIT each vector into m sub-vectors of d/m dimensions.
             2. TRAIN a small codebook (k-means with ksub centroids) for each sub-space.
             3. ENCODE a vector as m small integers: the nearest centroid id per sub-space.
             4. SEARCH with asymmetric distance computation (ADC): for the query, build
                a table[j][c] = distance(query piece j, centroid c). The distance to any
                encoded vector is then just m table lookups and additions. The query is
                not compressed, which keeps the error lower than compressing both sides.
             Total possible reconstructions: ksub ** m (here 64 ** 8, about 2.8e14) from only
             m * ksub = 512 stored centroids. That is why it compresses so well.

WHERE IT SHOWS UP (AI systems):
             FAISS `IndexPQ` and `IndexIVFPQ`, ScaNN, and the compressed tiers of most
             vector databases. Usually paired with IVF, then re-ranked with exact vectors.

TRADE-OFFS:  Memory drops 16-64x. Distances are approximate, so recall falls. The usual fix
             is to fetch a shortlist with PQ, then RE-RANK it with exact distances.
             Training cost grows with the number of sub-spaces and centroids.
"""
import random


def squared_distance(a, b):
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
            if counts[c]:
                centroids[c] = [s / counts[c] for s in sums[c]]
    return centroids


class ProductQuantizer:
    def __init__(self, dim, num_subspaces, centroids_per_subspace, seed=0):
        assert dim % num_subspaces == 0, "dim must split evenly into sub-spaces"
        self.m = num_subspaces
        self.ksub = centroids_per_subspace
        self.dsub = dim // num_subspaces
        self.rng = random.Random(seed)
        self.codebooks = []  # codebooks[j][c] is centroid c of sub-space j

    def _piece(self, v, j):
        return v[j * self.dsub:(j + 1) * self.dsub]

    def train(self, vectors, iterations=10):
        self.codebooks = [
            kmeans([self._piece(v, j) for v in vectors], self.ksub, iterations, self.rng)
            for j in range(self.m)
        ]

    def encode(self, v):
        # One small integer per sub-space: the id of the closest centroid.
        return tuple(
            min(range(self.ksub), key=lambda c: squared_distance(self._piece(v, j), self.codebooks[j][c]))
            for j in range(self.m)
        )

    def decode(self, code):
        # Lossy: returns the centroid pieces, not the original vector.
        return [x for j, c in enumerate(code) for x in self.codebooks[j][c]]

    def distance_table(self, query):
        # table[j][c] = distance from the query's piece j to centroid c. Built once per query.
        return [
            [squared_distance(self._piece(query, j), self.codebooks[j][c]) for c in range(self.ksub)]
            for j in range(self.m)
        ]

    def adc_distance(self, table, code):
        # The whole point: m lookups and adds, no per-dimension arithmetic.
        return sum(table[j][c] for j, c in enumerate(code))

    def search(self, query, codes, k):
        table = self.distance_table(query)
        order = sorted(range(len(codes)), key=lambda i: self.adc_distance(table, codes[i]))
        return order[:k]


def recall(found, truth):
    return len(set(found) & set(truth)) / len(truth)


def scenario_demo():
    """Real-world scenario: store vectors in about a tenth of the memory."""
    rng = random.Random(7)
    dim, n = 16, 1000
    centers = [[rng.uniform(0, 10) for _ in range(dim)] for _ in range(16)]
    vectors = [[x + rng.gauss(0, 1.0) for x in rng.choice(centers)] for _ in range(n)]
    queries = [[x + rng.gauss(0, 1.0) for x in rng.choice(centers)] for _ in range(20)]
    pq = ProductQuantizer(dim=dim, num_subspaces=8, centroids_per_subspace=64)
    pq.train(vectors, iterations=4)
    codes = [pq.encode(v) for v in vectors]

    raw_bytes = dim * 4                                      # obvious approach: float32 per dimension
    code_bytes = pq.m * (pq.ksub - 1).bit_length() // 8
    truth = [sorted(range(n), key=lambda i: squared_distance(q, vectors[i]))[:10] for q in queries]
    pq_recall = sum(recall(pq.search(q, codes, 10), t) for q, t in zip(queries, truth)) / len(queries)

    def rerank(q):
        shortlist = pq.search(q, codes, 100)
        return sorted(shortlist, key=lambda i: squared_distance(q, vectors[i]))[:10]

    rerank_recall = sum(recall(rerank(q), t) for q, t in zip(queries, truth)) / len(queries)
    assert raw_bytes // code_bytes >= 10 and rerank_recall > pq_recall
    print(f"measured: {raw_bytes} B -> {code_bytes} B per vector | recall PQ only = {pq_recall:.0%}, with exact re-rank = {rerank_recall:.0%}")
    return {"raw": raw_bytes, "naive": raw_bytes, "pattern": code_bytes, "ratio": raw_bytes // code_bytes,
            "pq_recall": f"{pq_recall:.0%}", "rerank_recall": f"{rerank_recall:.0%}"}


if __name__ == "__main__":
    rng = random.Random(7)
    dim, n = 16, 2000
    centers = [[rng.uniform(0, 10) for _ in range(dim)] for _ in range(16)]
    def point():
        return [x + rng.gauss(0, 1.0) for x in rng.choice(centers)]
    vectors = [point() for _ in range(n)]
    queries = [point() for _ in range(30)]

    pq = ProductQuantizer(dim=dim, num_subspaces=8, centroids_per_subspace=64)
    pq.train(vectors)
    codes = [pq.encode(v) for v in vectors]

    # Compression: 8 codes x 6 bits = 6 bytes, versus 16 float32 values = 64 bytes (~10x).
    bits_per_code = (pq.ksub - 1).bit_length()
    assert pq.m * bits_per_code // 8 == 6 and dim * 4 == 64

    # ADC identity: the table-lookup distance equals the exact distance from the query
    # to the DECODED vector. The tables are a speed trick, not an extra approximation.
    q = queries[0]
    table = pq.distance_table(q)
    for i in range(0, n, 250):
        assert abs(pq.adc_distance(table, codes[i]) - squared_distance(q, pq.decode(codes[i]))) < 1e-9

    # Lossy: decoding does not give the original vector back.
    assert pq.decode(codes[0]) != vectors[0]

    # Recall@10 of PQ-only ranking versus exact search. Useful but clearly lossy.
    truth = [sorted(range(n), key=lambda i: squared_distance(qq, vectors[i]))[:10] for qq in queries]
    pq_recall = sum(recall(pq.search(qq, codes, 10), t) for qq, t in zip(queries, truth)) / len(queries)
    assert 0.4 < pq_recall < 0.95, pq_recall

    # Re-ranking fixes most of the loss: take a PQ shortlist of 100, then sort the
    # shortlist by exact distance. This is the standard production pattern.
    def search_with_rerank(qq, shortlist=100, k=10):
        candidates = pq.search(qq, codes, shortlist)
        return sorted(candidates, key=lambda i: squared_distance(qq, vectors[i]))[:k]
    rerank_recall = sum(recall(search_with_rerank(qq), t) for qq, t in zip(queries, truth)) / len(queries)
    assert rerank_recall > pq_recall and rerank_recall > 0.95, (pq_recall, rerank_recall)

    scenario_demo()
    print("Product Quantization: all asserts passed")
