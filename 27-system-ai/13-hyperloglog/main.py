"""
HyperLogLog — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A site wants "unique visitors today" from a stream of 200,000 page views. An exact
             set stores every visitor id; HyperLogLog keeps 1,024 small registers and answers
             within a few percent, and registers from different servers merge.
PATTERN:     Cardinality estimation from rare hash patterns — the longest run of leading
             zeros you see in hashed items tells you roughly how many distinct items exist.
WHEN TO USE: you need "how many DISTINCT items?" over a huge or unbounded stream, in tiny
             fixed memory, and ~1-3% error is fine. Signal words: "unique visitors",
             "distinct users per day", "unique queries", "how many unique documents".
             (Redis PFCOUNT, BigQuery APPROX_COUNT_DISTINCT.)

PROBLEM:     add(item) many times, then count() -> approximate number of distinct items.
               add 100,000 distinct items (with repeats) -> count() ~ 100,000 +/- 3%

KEY IDEA:    A good hash makes bits look like fair coin flips. Seeing a hash that starts with
             k zeros has probability 2^-k, so about 2^k distinct items had to be seen first
             (the same logic as "I flipped 10 heads in a row, so I tried ~1000 times").
             One such maximum is noisy, so split the stream into m = 2^p buckets:
             - the first p hash bits choose a bucket (register),
             - the rest give rank = (position of the first 1-bit),
             - each register keeps the MAX rank it has seen.
             Combine the registers with a harmonic mean (it resists outliers):
               estimate = alpha * m^2 / sum(2^-register)
             Standard error is about 1.04 / sqrt(m). With p = 10 (1,024 registers) that is ~3%.
             Small counts use a "linear counting" correction based on empty registers.

TRADE-OFFS:  Memory is m small integers (about 1 KB here, 12 KB for p = 14 and ~0.8% error),
             independent of the number of items. Registers from separate streams merge by
             taking the element-wise max, so counts can be combined across machines.
             You cannot list the items, test membership, or delete.
"""
import hashlib
import math


class HyperLogLog:
    def __init__(self, p=10):
        self.p = p
        self.m = 1 << p
        self.registers = [0] * self.m
        # Bias-correction constant from the HyperLogLog paper (valid for m >= 128).
        self.alpha = 0.7213 / (1 + 1.079 / self.m)

    def add(self, item):
        h = int.from_bytes(hashlib.blake2b(str(item).encode("utf-8"), digest_size=8).digest(), "big")
        bucket = h >> (64 - self.p)                    # first p bits pick the register
        rest = h & ((1 << (64 - self.p)) - 1)          # remaining bits give the rank
        rank = (64 - self.p) - rest.bit_length() + 1   # position of the first 1-bit
        self.registers[bucket] = max(self.registers[bucket], rank)

    def count(self):
        estimate = self.alpha * self.m * self.m / sum(2.0 ** -r for r in self.registers)
        zeros = self.registers.count(0)
        if estimate <= 2.5 * self.m and zeros:
            # Small-range correction: with many empty registers, linear counting is more accurate.
            return round(self.m * math.log(self.m / zeros))
        return round(estimate)

    def merge(self, other):
        assert self.p == other.p
        merged = HyperLogLog(self.p)
        merged.registers = [max(a, b) for a, b in zip(self.registers, other.registers)]
        return merged


def scenario_demo():
    """Real-world scenario: count unique visitors from a stream of page views."""
    import random
    import sys
    rng = random.Random(32)
    visitors = 60_000
    views = [f"visitor-{rng.randrange(visitors)}" for _ in range(200_000)]

    seen = set(views)                                        # obvious approach: remember every visitor id
    exact_bytes = sys.getsizeof(seen) + sum(sys.getsizeof(v) for v in seen)
    hll = HyperLogLog(p=10)
    for v in views:
        hll.add(v)
    estimate = hll.count()
    error = abs(estimate - len(seen)) / len(seen)
    register_bytes = len(hll.registers)                      # one small integer per register
    assert error < 0.1 and exact_bytes > 100 * register_bytes
    print(f"measured: exact unique = {len(seen):,} | HyperLogLog = {estimate:,} ({error:.1%} off) | memory {exact_bytes:,} B vs {register_bytes:,} B")
    return {"views": len(views), "unique": len(seen), "estimate": estimate, "error": f"{error:.1%}",
            "naive": exact_bytes, "pattern": register_bytes}


if __name__ == "__main__":
    # Empty and tiny sets.
    assert HyperLogLog().count() == 0
    tiny = HyperLogLog()
    for i in range(5):
        tiny.add(f"u{i}")
    assert abs(tiny.count() - 5) <= 1

    # 100,000 distinct items: expected error ~3% (allow 3 standard errors).
    hll = HyperLogLog(p=10)
    for i in range(100_000):
        hll.add(f"user-{i}")
    err = abs(hll.count() - 100_000) / 100_000
    assert err < 0.10, err

    # Repeats do not change the answer: it counts DISTINCT items.
    before = hll.count()
    for i in range(100_000):
        hll.add(f"user-{i % 1000}")
    assert hll.count() == before

    # Merge = element-wise max, equal to one sketch over the union (overlap counted once).
    a, b = HyperLogLog(), HyperLogLog()
    for i in range(0, 60_000):
        a.add(f"id-{i}")
    for i in range(40_000, 100_000):
        b.add(f"id-{i}")
    union = a.merge(b)
    assert abs(union.count() - 100_000) / 100_000 < 0.10

    # Memory is fixed: 1,024 registers whether we saw 5 items or 5 billion.
    assert len(hll.registers) == 1024

    scenario_demo()
    print("HyperLogLog: all asserts passed")
