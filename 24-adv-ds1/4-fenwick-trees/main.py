"""
Fenwick Tree / Binary Indexed Tree — rebuild-it-cold walkthrough.

SCENARIO:    A shop records daily sales for 10,000 days and corrects past days when returns
             arrive. Cumulative totals ("sales up to day d") must stay current. Keeping a prefix
             array means rewriting every later entry on each correction; a Fenwick tree does
             the same in about log2(n) steps and is a few lines of code.
PATTERN:     a 1-indexed array where index i secretly covers a block of elements whose
             length is the lowest set bit of i. Point update and prefix sum both walk
             O(log n) indices by adding/removing that lowest set bit.
WHEN TO USE: prefix SUMS with point updates, when a segment tree would be overkill.
             Signal: "prefix sum + updates", "count of smaller elements", "cumulative
             frequency". Lighter and faster-constant than a segment tree, but sum-only.

PROBLEM: support update(i, delta) (add delta at index i) and prefix_sum(i) (sum of
  1..i), both 1-indexed.
  data [1,3,5,7,9,11]; prefix_sum(3)=9; update(3,+2); prefix_sum(3)=11

KEY IDEA: `i & (-i)` isolates i's lowest set bit — the size of the block tree[i]
  summarizes. To UPDATE, add that bit to climb to the next block that includes i. To
  QUERY a prefix, subtract that bit to jump to the previous disjoint block. A handful
  of jumps (one per set bit) covers everything -> O(log n).
"""


class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)   # 1-indexed

    def update(self, idx, delta):
        while idx <= self.size:
            self.tree[idx] += delta
            idx += idx & (-idx)        # move to the next block covering idx

    def prefix_sum(self, idx):
        result = 0
        while idx > 0:
            result += self.tree[idx]
            idx -= idx & (-idx)        # jump to the previous disjoint block
        return result

    def range_sum(self, left, right):  # inclusive, 1-indexed
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


def build(data):
    ft = FenwickTree(len(data))
    for i, val in enumerate(data, 1):
        ft.update(i, val)
    return ft


class _CountingList(list):
    """A list that counts reads and writes, so the demo measures cost instead of guessing."""
    def __init__(self, *args):
        super().__init__(*args)
        self.touches = 0

    def __getitem__(self, i):
        self.touches += 1
        return super().__getitem__(i)

    def __setitem__(self, i, v):
        self.touches += 1
        super().__setitem__(i, v)


def scenario_demo():
    """Real-world scenario: running sales totals that survive late corrections."""
    import random
    rng = random.Random(24)
    n, corrections = 10_000, 1000
    sales = [rng.randint(0, 500) for _ in range(n)]
    prefix, running = [], 0                                  # obvious approach: a prefix-total array
    for x in sales:
        running += x
        prefix.append(running)
    tree = build(sales)
    tree.tree = _CountingList(tree.tree)
    tree.tree.touches = 0

    naive_ops = 0
    for _ in range(corrections):
        day = rng.randrange(n)
        delta = rng.randint(-50, 50)
        for i in range(day, n):                              # every later total must be rewritten
            prefix[i] += delta
            naive_ops += 1
        tree.update(day + 1, delta)
        query_day = rng.randrange(n)
        assert tree.prefix_sum(query_day + 1) == prefix[query_day]    # same answer
    assert naive_ops > 20 * tree.tree.touches
    print(f"measured: prefix-array rewrites = {naive_ops:,} | Fenwick tree touches = {tree.tree.touches:,}")
    return {"n": n, "corrections": corrections, "naive": naive_ops, "pattern": tree.tree.touches}


if __name__ == "__main__":
    ft = build([1, 3, 5, 7, 9, 11])
    assert ft.prefix_sum(3) == 9        # 1+3+5
    assert ft.prefix_sum(6) == 36       # whole array
    assert ft.range_sum(2, 4) == 15     # 3+5+7
    ft.update(3, 2)                     # 5 -> 7
    assert ft.prefix_sum(3) == 11       # 1+3+7
    assert ft.range_sum(3, 3) == 7      # single element after update
    assert ft.prefix_sum(0) == 0        # empty prefix
    scenario_demo()
    print("Fenwick Tree (BIT): all asserts passed")
