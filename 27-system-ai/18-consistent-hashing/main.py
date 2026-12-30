"""
Consistent Hashing — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

SCENARIO:    A vector index is split across 4 servers by `hash(key) % 4`. Adding a fifth server
             changes the modulus, so about 80% of all keys move to a different server and must be
             copied. On a hash ring, only the keys the new server takes over (about 20%) move.
PATTERN:     Hash ring — place both keys and servers on a circle; a key belongs to the next
             server clockwise. Adding or removing a server moves only a small share of keys.
WHEN TO USE: you spread keys across machines that come and go. Signal words: "shard a vector
             index", "distributed cache", "load balancing with sticky keys", "add a node
             without reshuffling everything". Plain `hash(key) % N` is the baseline to beat.

PROBLEM:     Map a key to one of N nodes so that changing N relocates few keys.
               4 nodes -> 5 nodes:  hash % N moves ~80% of keys,  a ring moves ~20%

KEY IDEA:    Hash each node to MANY points on a 0..2^64 ring ("virtual nodes"). To find a key's
             node, hash the key and take the first node point at or after it, wrapping around.
             - Adding a node takes over only the arcs just before its points.
             - Removing a node hands its arcs to the next nodes on the ring.
             - Many virtual nodes per server smooth out the load (one point per server
               would give very uneven arcs).
             Implementation: keep the points in a sorted list and use binary search (bisect).

TRADE-OFFS:  Lookup O(log(N * vnodes)). Memory O(N * vnodes). More virtual nodes give better
             balance and a bigger ring. Heterogeneous machines get weight by getting more
             virtual nodes. Alternatives: rendezvous hashing (no ring, O(N) lookup) and
             jump consistent hash (no memory, but nodes can only be added or removed at the end).
"""
import bisect
import hashlib


def stable_hash(text):
    return int.from_bytes(hashlib.blake2b(text.encode("utf-8"), digest_size=8).digest(), "big")


class HashRing:
    def __init__(self, nodes=(), vnodes=100):
        self.vnodes = vnodes
        self.points = []     # sorted hash points
        self.owner = {}      # hash point -> node name
        for node in nodes:
            self.add_node(node)

    def add_node(self, node):
        for i in range(self.vnodes):
            point = stable_hash(f"{node}#{i}")
            bisect.insort(self.points, point)
            self.owner[point] = node

    def remove_node(self, node):
        for i in range(self.vnodes):
            point = stable_hash(f"{node}#{i}")
            self.points.remove(point)
            del self.owner[point]

    def get_node(self, key):
        # First point at or after the key's hash; wrap to the start of the ring if past the end.
        idx = bisect.bisect_left(self.points, stable_hash(key)) % len(self.points)
        return self.owner[self.points[idx]]


def scenario_demo():
    """Real-world scenario: add a fifth server to a four-server index."""
    keys = [f"key-{i}" for i in range(10_000)]

    naive_moved = sum(stable_hash(k) % 4 != stable_hash(k) % 5 for k in keys)   # obvious approach: hash modulo N
    ring = HashRing(["n1", "n2", "n3", "n4"])
    before = {k: ring.get_node(k) for k in keys}
    ring.add_node("n5")
    ring_moved = sum(before[k] != ring.get_node(k) for k in keys)
    assert naive_moved > 0.7 * len(keys) and ring_moved < 0.35 * len(keys)
    print(f"measured: modulo moved {naive_moved:,} of {len(keys):,} keys | hash ring moved {ring_moved:,}")
    return {"keys": len(keys), "naive": naive_moved, "pattern": ring_moved}


if __name__ == "__main__":
    keys = [f"key-{i}" for i in range(10_000)]
    nodes = ["n1", "n2", "n3", "n4"]
    ring = HashRing(nodes)
    before = {k: ring.get_node(k) for k in keys}

    # Deterministic: the same key always maps to the same node.
    assert all(ring.get_node(k) == before[k] for k in keys[:100])

    # Balance: each node holds roughly a quarter of the keys.
    load = {n: sum(1 for v in before.values() if v == n) for n in nodes}
    assert max(load.values()) / min(load.values()) < 1.6, load

    # Adding a 5th node moves only the keys it takes over, about 1/5 of them,
    # and every moved key moves TO the new node (nothing shuffles between old nodes).
    ring.add_node("n5")
    after = {k: ring.get_node(k) for k in keys}
    moved = [k for k in keys if before[k] != after[k]]
    assert len(moved) / len(keys) < 0.35
    assert all(after[k] == "n5" for k in moved)

    # The naive approach for comparison: hash % N reshuffles most keys going from 4 to 5 nodes.
    naive_moved = sum(stable_hash(k) % 4 != stable_hash(k) % 5 for k in keys) / len(keys)
    assert naive_moved > 0.7, naive_moved

    # Removing a node only relocates that node's keys.
    ring.remove_node("n5")
    assert {k: ring.get_node(k) for k in keys} == before

    # Wrap-around works for any key, including one that hashes past the last point.
    assert ring.get_node("zzz-wrap") in nodes

    scenario_demo()
    print("Consistent Hashing: all asserts passed")
