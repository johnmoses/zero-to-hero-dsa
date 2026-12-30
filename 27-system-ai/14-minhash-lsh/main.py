"""
MinHash + LSH — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A team wants to remove near-duplicates from 200 documents before training.
             Comparing every pair of documents costs n(n-1)/2 set comparisons, which is 19,900
             here and about 5 trillion for 100 million. MinHash signatures with LSH buckets
             surface only the pairs that are likely similar.
PATTERN:     Similarity-preserving hashing — compress each set into a short signature whose
             matching positions estimate Jaccard similarity, then bucket signatures so that
             similar items collide on purpose (Locality-Sensitive Hashing).
WHEN TO USE: find near-duplicates among millions of documents without comparing every pair.
             Signal words: "dedupe a training corpus", "near-duplicate pages/chunks",
             "plagiarism", "cluster similar items". Comparing all pairs is O(n^2).

PROBLEM:     Given documents, find pairs with Jaccard similarity above a threshold.
               Jaccard(A, B) = |A intersect B| / |A union B|     (shingle sets)

KEY IDEA:    MinHash: apply a random hash function to every element of a set and keep the
             MINIMUM. For two sets, the probability their minimums are equal is exactly their
             Jaccard similarity (the minimum over A union B lies in the intersection with that
             probability). Repeat with `num_perm` hash functions: the fraction of matching
             signature positions estimates Jaccard.
             LSH banding: cut the signature into b bands of r rows. Two documents become
             candidates if ANY band matches exactly. The chance of that is 1 - (1 - s^r)^b for
             true similarity s, which is an S-curve with its steep part near (1/b)^(1/r).
             Pick b and r to put that threshold where you want it.

TRADE-OFFS:  Candidates are probabilistic: some true pairs are missed, some false pairs appear.
             Verify candidates with the real Jaccard (or edit distance) afterwards. Signature
             size trades accuracy for memory. Tune b and r for the threshold you care about.
"""
import random

PRIME = (1 << 61) - 1


def shingles(text, k=3):
    # Overlapping word k-grams. A small edit only changes a few shingles.
    words = text.split()
    return {" ".join(words[i:i + k]) for i in range(len(words) - k + 1)}


def jaccard(a, b):
    return len(a & b) / len(a | b)


def stable_hash(s):
    # Python's hash() is randomized per run for strings; use a deterministic FNV-1a instead.
    h = 14695981039346656037
    for byte in s.encode("utf-8"):
        h = ((h ^ byte) * 1099511628211) % (1 << 64)
    return h


class MinHasher:
    def __init__(self, num_perm=64, seed=1):
        rng = random.Random(seed)
        self.params = [(rng.randrange(1, PRIME), rng.randrange(PRIME)) for _ in range(num_perm)]

    def signature(self, items):
        hashed = [stable_hash(s) for s in items]
        # For each of the random hash functions (a*x + b) mod p, keep the minimum value.
        return tuple(min((a * x + b) % PRIME for x in hashed) for a, b in self.params)

    @staticmethod
    def estimate_jaccard(sig1, sig2):
        return sum(x == y for x, y in zip(sig1, sig2)) / len(sig1)


def lsh_candidates(signatures, bands, rows):
    # Documents sharing the exact same band land in the same bucket and become candidates.
    assert all(len(s) == bands * rows for s in signatures.values())
    buckets, pairs = {}, set()
    for doc_id, sig in signatures.items():
        for band in range(bands):
            key = (band, sig[band * rows:(band + 1) * rows])
            for other in buckets.setdefault(key, []):
                pairs.add((other, doc_id))
            buckets[key].append(doc_id)
    return pairs


def scenario_demo():
    """Real-world scenario: find near-duplicate documents without comparing every pair."""
    rng = random.Random(33)
    vocab = [f"w{i}" for i in range(3000)]
    docs = {f"doc{i}": [rng.choice(vocab) for _ in range(200)] for i in range(190)}
    planted = []
    for i in range(10):                                      # plant 10 near-duplicate pairs
        base = docs[f"doc{i}"]
        copy = list(base)
        for pos in rng.sample(range(len(copy)), 4):
            copy[pos] = rng.choice(vocab)
        docs[f"dup{i}"] = copy
        planted.append((f"doc{i}", f"dup{i}"))
    sets = {k: shingles(" ".join(v)) for k, v in docs.items()}

    names = list(sets)
    all_pairs = len(names) * (len(names) - 1) // 2           # obvious approach: compare every pair
    hasher = MinHasher(num_perm=64)
    sigs = {k: hasher.signature(s) for k, s in sets.items()}
    candidates = lsh_candidates(sigs, bands=16, rows=4)
    found = sum(1 for a, b in planted if (a, b) in candidates or (b, a) in candidates)
    assert found == len(planted) and len(candidates) < all_pairs // 100
    print(f"measured: all pairs = {all_pairs:,} | LSH candidates = {len(candidates)} | planted duplicates found = {found}/{len(planted)}")
    return {"n": len(names), "naive": all_pairs, "pattern": len(candidates), "found": found, "planted": len(planted)}


if __name__ == "__main__":
    rng = random.Random(5)
    vocab = [f"w{i}" for i in range(2000)]

    def make_doc(n_words=200):
        return [rng.choice(vocab) for _ in range(n_words)]

    def near_duplicate(words, edits):
        copy = list(words)
        for i in rng.sample(range(len(copy)), edits):
            copy[i] = rng.choice(vocab)
        return copy

    base = make_doc()
    docs = {f"doc{i}": make_doc() for i in range(40)}      # unrelated documents
    docs["base"] = base
    docs["base_copy"] = near_duplicate(base, edits=4)       # 2% of words changed; each word sits in 3 shingles
    texts = {k: " ".join(v) for k, v in docs.items()}
    sets = {k: shingles(t) for k, t in texts.items()}

    # Exact Jaccard: near-duplicates are very similar, unrelated documents are not.
    assert jaccard(sets["base"], sets["base_copy"]) > 0.8
    assert jaccard(sets["base"], sets["doc0"]) < 0.05

    # MinHash estimates Jaccard from 64 numbers instead of whole shingle sets.
    hasher = MinHasher(num_perm=64)
    sigs = {k: hasher.signature(s) for k, s in sets.items()}
    est = MinHasher.estimate_jaccard(sigs["base"], sigs["base_copy"])
    assert abs(est - jaccard(sets["base"], sets["base_copy"])) < 0.15, est
    assert MinHasher.estimate_jaccard(sigs["base"], sigs["doc0"]) < 0.15

    # LSH with 16 bands x 4 rows: threshold ~ (1/16)^(1/4) = 0.5.
    pairs = lsh_candidates(sigs, bands=16, rows=4)
    assert ("base", "base_copy") in pairs or ("base_copy", "base") in pairs
    # Far fewer candidate pairs than all 41 * 40 / 2 = 820 pairs.
    assert len(pairs) < 20, len(pairs)

    scenario_demo()
    print("MinHash + LSH: all asserts passed")
