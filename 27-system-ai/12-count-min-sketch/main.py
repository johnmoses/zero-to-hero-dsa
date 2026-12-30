"""
Count-Min Sketch — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

PATTERN:     Probabilistic frequency counting — a small 2D array of counters, one hash per
             row. Estimates never undercount, and overcount by a bounded amount.
WHEN TO USE: you must count how often items occur in a stream too large or too varied for a
             hash map. Signal words: "heavy hitters", "top trending queries", "per-user
             request counts at scale", "frequency of tokens/ngrams in a huge corpus".

PROBLEM:     Support add(item) and estimate(item) -> count, in fixed memory.
               stream: a a a b b c        estimate("a") >= 3, usually exactly 3

KEY IDEA:    Keep `depth` rows of `width` counters. add(): for each row, hash the item to a
             column and increment that counter. estimate(): look at the same counter in
             every row and return the MINIMUM.
             Collisions only ever ADD to a counter, so every counter is >= the true count.
             The minimum across independent rows is the least-polluted one.
             Sizing: width = ceil(e / eps), depth = ceil(ln(1 / delta)).
             Guarantee: estimate <= true + eps * N with probability >= 1 - delta
             (N = total items added).

TRADE-OFFS:  Memory is fixed, O(width * depth), regardless of how many distinct items appear.
             Overestimates only, so it suits "is this frequent?" questions, not exact counts
             of rare items. Cannot list the keys; pair it with a small heap of candidates to
             track the top-k. Compare with Bloom filter (membership) and HyperLogLog
             (distinct counts), which answer different questions.
"""
import hashlib
import math


class CountMinSketch:
    def __init__(self, epsilon, delta):
        self.width = math.ceil(math.e / epsilon)
        self.depth = math.ceil(math.log(1 / delta))
        self.table = [[0] * self.width for _ in range(self.depth)]
        self.total = 0

    def _column(self, item, row):
        # A different salt per row gives each row its own hash function.
        digest = hashlib.blake2b(str(item).encode("utf-8"), digest_size=8, salt=bytes([row]) * 8).digest()
        return int.from_bytes(digest, "big") % self.width

    def add(self, item, count=1):
        self.total += count
        for row in range(self.depth):
            self.table[row][self._column(item, row)] += count

    def estimate(self, item):
        # Min across rows: collisions inflate counters, so the smallest one is closest to the truth.
        return min(self.table[row][self._column(item, row)] for row in range(self.depth))


if __name__ == "__main__":
    cms = CountMinSketch(epsilon=0.01, delta=0.01)
    assert cms.width == 272 and cms.depth == 5      # 1,360 counters in total

    # Tiny example: exact when there are no collisions.
    small = CountMinSketch(epsilon=0.001, delta=0.01)
    for item in "aaabbc":
        small.add(item)
    assert [small.estimate(x) for x in "abc"] == [3, 2, 1]
    assert small.estimate("never-seen") == 0

    # A skewed stream: item i appears about 2000 / (i + 1) times (a few heavy hitters, a long tail).
    truth = {}
    for i in range(500):
        count = 2000 // (i + 1)
        if count:
            truth[f"q{i}"] = count
            cms.add(f"q{i}", count)
    assert cms.total == sum(truth.values())

    # Never undercounts, for every item. This is the one-sided guarantee.
    assert all(cms.estimate(k) >= v for k, v in truth.items())

    # Overcount stays within eps * N for almost every item (the delta failure budget).
    bound = 0.01 * cms.total
    within = sum(cms.estimate(k) - v <= bound for k, v in truth.items()) / len(truth)
    assert within >= 0.99, within

    # Heavy hitters are easy to see: the top item is estimated near its true count.
    assert abs(cms.estimate("q0") - truth["q0"]) <= bound

    print("Count-Min Sketch: all asserts passed")
