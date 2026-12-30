"""
Bloom Filter — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A pipeline embeds 100,000 document chunks and must skip chunks it has already
             processed. Remembering every id in a set costs memory proportional to the ids
             themselves; a Bloom filter stores a few bits per id and accepts a small, known
             chance of wrongly skipping something new.
PATTERN:     Probabilistic membership — trade a small, tunable chance of a false "yes"
             for a large cut in memory. Never a false "no".
WHEN TO USE: you need "have I seen this?" over a set too big to store exactly, and a
             rare wrong "yes" is cheap to recover from. Signal words: "dedupe billions
             of documents", "skip a disk/network lookup if the key is surely absent",
             "crawler already visited this URL?", "is this chunk already embedded?".
             Do NOT use it when you must delete items, or when a false "yes" is costly.

PROBLEM:     Build a set with add(item) and might_contain(item).
               add("a"); might_contain("a")  -> True   (always)
               might_contain("never-added")  -> False  (almost always; True with prob ~p)

KEY IDEA:    Keep a bit array of m bits and k hash functions. add() sets k bits.
             might_contain() checks the same k bits.
               - any bit is 0  -> the item was DEFINITELY never added (no false negatives).
               - all bits are 1 -> it was PROBABLY added (other items may have set them).
             You pick the target false-positive rate p and expected item count n; the
             sizing formulas give m and k:
               m = -n * ln(p) / (ln 2)^2        k = (m / n) * ln 2
             Rule of thumb: ~9.6 bits per item gives p = 1%; ~14.4 bits gives 0.1%.

WHERE IT SHOWS UP (AI systems):
             Dedup of training/RAG corpora before embedding (skip chunks already seen),
             a cheap guard in front of a vector DB or cache ("is this id possibly there?"),
             and LSM-tree databases that skip disk reads for keys that are absent.

TRADE-OFFS:  Time O(k) per operation. Space O(m) bits, independent of item size.
             Cannot delete (clearing a bit could erase other items); use a counting
             Bloom filter or a cuckoo filter if you need deletes.
             Exceeding the planned n makes p rise quickly; size for the growth you expect.
"""
import hashlib
import math


class BloomFilter:
    def __init__(self, expected_items, false_positive_rate):
        n, p = expected_items, false_positive_rate
        # Sizing formulas from the docstring: bits first, then hashes from bits-per-item.
        self.num_bits = math.ceil(-n * math.log(p) / (math.log(2) ** 2))
        self.num_hashes = max(1, round(self.num_bits / n * math.log(2)))
        self.bits = bytearray((self.num_bits + 7) // 8)

    def _positions(self, item):
        # Python's built-in hash() is randomized per process for strings, so it would
        # give different answers on each run. Use a stable hash instead.
        digest = hashlib.blake2b(str(item).encode("utf-8"), digest_size=16).digest()
        h1 = int.from_bytes(digest[:8], "big")
        # Double hashing: derive k positions from two hashes instead of computing k
        # independent ones. `| 1` keeps h2 odd so the probe sequence varies.
        h2 = int.from_bytes(digest[8:], "big") | 1
        return [(h1 + i * h2) % self.num_bits for i in range(self.num_hashes)]

    def add(self, item):
        for pos in self._positions(item):
            self.bits[pos >> 3] |= 1 << (pos & 7)

    def might_contain(self, item):
        # Any zero bit proves absence. All ones only suggests presence.
        return all(self.bits[pos >> 3] & (1 << (pos & 7)) for pos in self._positions(item))


def scenario_demo():
    """Real-world scenario: skip document chunks that were already embedded."""
    import sys
    n = 100_000
    chunk_ids = [f"chunk-{i:07d}" for i in range(n)]

    seen = set(chunk_ids)                                    # obvious approach: remember every id
    exact_bytes = sys.getsizeof(seen) + sum(sys.getsizeof(c) for c in chunk_ids)

    bloom = BloomFilter(expected_items=n, false_positive_rate=0.01)
    for c in chunk_ids:
        bloom.add(c)
    assert all(bloom.might_contain(c) for c in chunk_ids)    # never skips a chunk it has seen
    unseen = [f"new-{i:07d}" for i in range(20_000)]
    false_rate = sum(bloom.might_contain(u) for u in unseen) / len(unseen)
    bloom_bytes = len(bloom.bits)
    assert false_rate < 0.02 and exact_bytes > 20 * bloom_bytes
    print(f"measured: exact set = {exact_bytes:,} bytes (CPython) | Bloom filter = {bloom_bytes:,} bytes | false positives = {false_rate:.2%}")
    return {"n": n, "naive": exact_bytes, "pattern": bloom_bytes, "false_rate": f"{false_rate:.1%}"}


if __name__ == "__main__":
    bf = BloomFilter(expected_items=1000, false_positive_rate=0.01)

    # Sizing: ~9.6 bits per item and 7 hash functions for p = 1%.
    assert bf.num_bits == 9586 and bf.num_hashes == 7

    # Empty filter says "no" to everything.
    assert not bf.might_contain("anything")

    for i in range(1000):
        bf.add(f"doc-{i}")

    # No false negatives: every added item must be found. This is the hard guarantee.
    assert all(bf.might_contain(f"doc-{i}") for i in range(1000))

    # False positives: probe 10,000 items that were never added. The measured rate
    # should land near the 1% target (allow 2x slack for sampling noise).
    false_positives = sum(bf.might_contain(f"other-{i}") for i in range(10_000))
    rate = false_positives / 10_000
    assert rate < 0.02, rate

    # Memory: 1000 items in ~1.2 KB, versus storing ~8-byte keys exactly (~8 KB plus
    # overhead) and far more for long strings such as full documents.
    assert len(bf.bits) < 1300

    # Adding the same item twice changes nothing (idempotent).
    before = bytes(bf.bits)
    bf.add("doc-1")
    assert bytes(bf.bits) == before

    scenario_demo()
    print("Bloom Filter: all asserts passed")
