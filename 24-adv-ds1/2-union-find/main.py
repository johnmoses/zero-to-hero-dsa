"""
Union-Find (Disjoint Set Union) — rebuild-it-cold walkthrough.

SCENARIO:    A customer database has 2,000 records and 1,500 "same person" matches. Are two
             records the same customer, and how many distinct customers are there? Relabeling
             every record of a group each time two groups merge costs the size of the data per
             merge; union-find with path compression does a handful of steps per merge.
PATTERN:     maintain a partition of elements into disjoint sets with two near-O(1)
             operations: find (which set is x in?) and union (merge two sets).
WHEN TO USE: connectivity questions, counting connected components, cycle detection
             in an UNDIRECTED graph, Kruskal's MST. Signal words: "are these
             connected?", "number of groups", "merge accounts", "friend circles".

IDEA: each set is a tree; its root is the set's id. find(x) walks to the root; two
  elements are in the same set iff they share a root. union links one root under the
  other. Two optimizations keep the trees nearly flat:
    - path compression: find re-points nodes straight at the root as it returns.
    - union by rank: attach the shorter tree under the taller one.
  Together they give effectively O(1) amortized per operation.
"""


class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))  # each element starts as its own root
        self.rank = [0] * size           # upper bound on tree height per root

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return False                 # already together; no merge happened
        # union by rank: hang the shorter tree under the taller
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1
        return True

    def connected(self, x, y):
        return self.find(x) == self.find(y)


class _CountingList(list):
    """A list that counts element reads, so the demo measures cost instead of guessing."""
    def __init__(self, *args):
        super().__init__(*args)
        self.reads = 0

    def __getitem__(self, i):
        self.reads += 1
        return super().__getitem__(i)


def scenario_demo():
    """Real-world scenario: merge duplicate customer records."""
    import random
    rng = random.Random(22)
    n, num_links = 2000, 1500
    links = [(rng.randrange(n), rng.randrange(n)) for _ in range(num_links)]

    label, naive_ops = list(range(n)), 0                     # obvious approach: relabel the whole group on merge
    for a, b in links:
        la, lb = label[a], label[b]
        if la != lb:
            for i in range(n):
                naive_ops += 1
                if label[i] == lb:
                    label[i] = la
    naive_customers = len(set(label))

    uf = UnionFind(n)
    uf.parent = _CountingList(uf.parent)
    for a, b in links:
        uf.union(a, b)
    customers = len({uf.find(i) for i in range(n)})
    pattern_ops = uf.parent.reads
    pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(200)]
    assert customers == naive_customers                      # same answer
    assert all(uf.connected(a, b) == (label[a] == label[b]) for a, b in pairs)
    assert naive_ops > 5 * pattern_ops
    print(f"measured: customers = {customers} | relabeling steps = {naive_ops:,} | union-find parent reads = {pattern_ops:,}")
    return {"n": n, "links": num_links, "customers": customers, "naive": naive_ops, "pattern": pattern_ops}


if __name__ == "__main__":
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(1, 2)                       # now {0,1,2} together
    assert uf.connected(0, 2) is True
    assert uf.connected(3, 2) is False   # 3 is still on its own
    assert uf.union(0, 2) is False       # already in the same set
    assert uf.union(3, 4) is True        # a fresh merge returns True
    assert uf.connected(3, 4) is True

    # count components by counting distinct roots
    roots = {uf.find(i) for i in range(5)}
    assert len(roots) == 2               # {0,1,2} and {3,4}
    scenario_demo()
    print("Union-Find (DSU): all asserts passed")
