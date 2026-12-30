"""
HNSW (Hierarchical Navigable Small World) — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A search service needs high recall at a few milliseconds over a collection that
             keeps growing. IVF scans whole clusters; HNSW hops through a proximity graph and
             computes only a few hundred distances however large the collection gets.
PATTERN:     Greedy search on a layered proximity graph — a few long-range "express" links
             on sparse upper layers, dense local links on the bottom layer. Approximate
             nearest neighbor (ANN) search with roughly logarithmic cost.
WHEN TO USE: you need low-latency, high-recall vector search and can afford RAM for the
             graph. Signal words: "semantic search latency", "millions of embeddings",
             "recall above 95% at a few milliseconds", "online inserts". It is the default
             index in many vector databases (pgvector, Qdrant, Weaviate, FAISS HNSW).

PROBLEM:     Given vectors inserted one by one and a query, return the k nearest ids while
             computing far fewer distances than a full scan.

KEY IDEA:    Think of a skip list, but over a graph (the same idea as a road map: highways
             first, then local streets).
             - Each vector gets a random top level L. Most get 0, few get 1, fewer get 2...
               (L = floor(-ln(U) * mL), with mL = 1 / ln(M)). Upper layers are sparse.
             - SEARCH: start at the entry point on the top layer. Greedily hop to whichever
               neighbor is closer to the query until no neighbor improves. Drop one layer
               and repeat from there. On layer 0, widen the search to a beam of `ef`
               candidates and return the best k.
             - INSERT: descend the same way to find the new vector's neighborhood on each
               of its layers, link it to its M closest neighbors, and prune neighbor lists
               that grow beyond the cap so degrees stay bounded.
             Dials: M (links per node; more = better recall, more memory),
             ef_construction (build quality), ef_search (query beam; the recall/latency dial).

TRADE-OFFS:  Fast and high recall, but the graph lives in RAM (vectors plus ~M links each),
             builds slower than IVF, and deletes are awkward (usually tombstones).
             This file is a teaching version: it keeps the layered structure and beam search
             but uses the simple "M closest" neighbor rule instead of the paper's diversity
             heuristic. A side effect: with a small M (8 on clustered data) recall levels off
             around 0.85-0.9 no matter how large ef_search is, because the graph is poorly
             connected. A bigger beam cannot fix a graph that lacks the links; raise M.
"""
import heapq
import math
import random


def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


class HNSW:
    def __init__(self, m=8, ef_construction=40, seed=0):
        self.m = m
        self.m_max0 = 2 * m              # layer 0 is denser, as in the paper
        self.ef_construction = ef_construction
        self.level_mult = 1.0 / math.log(m)
        self.rng = random.Random(seed)
        self.vectors = []
        self.links = []                  # links[node][layer] -> list of neighbor ids
        self.entry = None
        self.top_layer = -1
        self.distance_computations = 0   # the cost we are trying to keep low

    def _dist(self, query, node):
        self.distance_computations += 1
        return squared_distance(query, self.vectors[node])

    def _search_layer(self, query, entry_points, ef, layer):
        # Beam search. `candidates` is a min-heap of nodes to expand (closest first).
        # `best` is a max-heap (negated) holding the ef closest nodes found so far.
        visited = set(entry_points)
        candidates = [(self._dist(query, e), e) for e in entry_points]
        heapq.heapify(candidates)
        best = [(-d, e) for d, e in candidates]
        heapq.heapify(best)
        while candidates:
            dist, node = heapq.heappop(candidates)
            # Stop when the closest unexpanded candidate is worse than our worst kept result.
            if len(best) >= ef and dist > -best[0][0]:
                break
            for nb in self.links[node][layer]:
                if nb in visited:
                    continue
                visited.add(nb)
                d = self._dist(query, nb)
                if len(best) < ef or d < -best[0][0]:
                    heapq.heappush(candidates, (d, nb))
                    heapq.heappush(best, (-d, nb))
                    if len(best) > ef:
                        heapq.heappop(best)
        return sorted((-nd, n) for nd, n in best)   # [(distance, node)] closest first

    def add(self, vector):
        node = len(self.vectors)
        self.vectors.append(vector)
        level = int(-math.log(1.0 - self.rng.random()) * self.level_mult)
        self.links.append([[] for _ in range(level + 1)])
        if self.entry is None:
            self.entry, self.top_layer = node, level
            return node
        current = [self.entry]
        # Above the new node's top level: just descend greedily (ef = 1).
        for layer in range(self.top_layer, level, -1):
            current = [self._search_layer(vector, current, 1, layer)[0][1]]
        # On each layer the node lives on: find neighbors with a wider beam, then link.
        for layer in range(min(level, self.top_layer), -1, -1):
            found = self._search_layer(vector, current, self.ef_construction, layer)
            neighbors = [n for _, n in found[:self.m]]
            self.links[node][layer] = list(neighbors)
            cap = self.m_max0 if layer == 0 else self.m
            for nb in neighbors:
                self.links[nb][layer].append(node)
                if len(self.links[nb][layer]) > cap:   # prune: keep the closest `cap`
                    self.links[nb][layer].sort(key=lambda x: squared_distance(self.vectors[nb], self.vectors[x]))
                    del self.links[nb][layer][cap:]
            current = [n for _, n in found]
        if level > self.top_layer:
            self.entry, self.top_layer = node, level
        return node

    def search(self, query, k, ef_search=40):
        current = [self.entry]
        for layer in range(self.top_layer, 0, -1):
            current = [self._search_layer(query, current, 1, layer)[0][1]]
        found = self._search_layer(query, current, max(ef_search, k), 0)
        return [n for _, n in found[:k]]


def brute_force(vectors, query, k):
    return sorted(range(len(vectors)), key=lambda i: squared_distance(query, vectors[i]))[:k]


def scenario_demo():
    """Real-world scenario: high-recall nearest-neighbor search without scanning."""
    rng = random.Random(3)
    dim, n = 8, 1500
    centers = [[rng.uniform(0, 10) for _ in range(dim)] for _ in range(12)]
    vectors = [[x + rng.gauss(0, 1.0) for x in rng.choice(centers)] for _ in range(n)]
    queries = [[x + rng.gauss(0, 1.0) for x in rng.choice(centers)] for _ in range(20)]
    index = HNSW(m=16, ef_construction=100)
    for v in vectors:
        index.add(v)
    hits, cost = 0, 0
    for q in queries:
        before = index.distance_computations
        found = index.search(q, 10, ef_search=40)
        cost += index.distance_computations - before
        hits += len(set(found) & set(brute_force(vectors, q, 10)))
    recall, per_query = hits / (10 * len(queries)), cost / len(queries)
    assert recall > 0.9 and per_query < 0.2 * n
    print(f"measured: full scan = {n:,} distances/query | HNSW = {per_query:,.0f} distances/query at recall {recall:.0%}")
    return {"n": n, "naive": n, "pattern": round(per_query), "recall": f"{recall:.0%}"}


if __name__ == "__main__":
    rng = random.Random(3)
    dim, n = 8, 1500
    centers = [[rng.uniform(0, 10) for _ in range(dim)] for _ in range(12)]
    def point():
        return [x + rng.gauss(0, 1.0) for x in rng.choice(centers)]
    vectors = [point() for _ in range(n)]
    queries = [point() for _ in range(30)]

    index = HNSW(m=16, ef_construction=100)
    for v in vectors:
        index.add(v)

    # Structure: the layers thin out as they go up (most nodes live only on layer 0).
    layer_counts = [sum(1 for l in index.links if len(l) > layer) for layer in range(index.top_layer + 1)]
    assert layer_counts[0] == n and all(a >= b for a, b in zip(layer_counts, layer_counts[1:]))
    # Degree is bounded, so memory per node is bounded.
    assert all(len(l[0]) <= index.m_max0 for l in index.links)

    def measure(ef):
        hits, cost = 0, 0
        for q in queries:
            before = index.distance_computations
            found = index.search(q, 10, ef_search=ef)
            cost += index.distance_computations - before
            hits += len(set(found) & set(brute_force(vectors, q, 10)))
        return hits / (10 * len(queries)), cost / len(queries)

    recall_small, cost_small = measure(10)
    recall_large, cost_large = measure(80)

    # A larger beam (ef_search) costs more distance computations and never lowers recall.
    assert recall_small <= recall_large and cost_small < cost_large
    assert recall_large > 0.95, recall_large
    # The point of the index: far fewer distance computations than the n = 1500 of a full scan.
    assert cost_small < 0.2 * n and cost_large < 0.6 * n, (cost_small, cost_large)

    # A stored vector is its own nearest neighbor.
    assert index.search(vectors[321], 1, ef_search=40) == [321]

    scenario_demo()
    print("HNSW: all asserts passed")
