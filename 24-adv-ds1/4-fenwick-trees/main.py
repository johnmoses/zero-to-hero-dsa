"""
Fenwick Tree / Binary Indexed Tree — rebuild-it-cold walkthrough.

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


if __name__ == "__main__":
    ft = build([1, 3, 5, 7, 9, 11])
    assert ft.prefix_sum(3) == 9        # 1+3+5
    assert ft.prefix_sum(6) == 36       # whole array
    assert ft.range_sum(2, 4) == 15     # 3+5+7
    ft.update(3, 2)                     # 5 -> 7
    assert ft.prefix_sum(3) == 11       # 1+3+7
    assert ft.range_sum(3, 3) == 7      # single element after update
    assert ft.prefix_sum(0) == 0        # empty prefix
    print("Fenwick Tree (BIT): all asserts passed")
