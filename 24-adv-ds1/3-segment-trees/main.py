"""
Segment Tree (Range Sum) — rebuild-it-cold walkthrough.

PATTERN:     a binary tree over array ranges — each node stores an aggregate (here a
             sum) of a segment; children split the segment in half. Point update and
             range query both touch O(log n) nodes.
WHEN TO USE: MANY interleaved updates AND range queries (sum/min/max/gcd) on a
             mutable array. Signal: "range query with updates", "mutable prefix/range
             aggregate". (Static array -> plain prefix sum; sum-only -> Fenwick is lighter.)

PROBLEM: support range_sum(l, r) and point update(i, val) on an array.
  [1,3,5,7,9,11]; sum(1,3)=15; update(1,10); sum(1,3)=22

KEY IDEA: a node covering [start, end] holds the sum of that segment; its two children
  cover the halves. A query splits into "fully inside" nodes (return stored sum) and
  recurses only where ranges partially overlap. An update walks one root-to-leaf path
  and re-sums each node on the way back up. Both are O(log n).
"""


class SegmentTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * (4 * self.n)
        if self.n:
            self._build(data, 0, 0, self.n - 1)

    def _build(self, data, node, start, end):
        if start == end:
            self.tree[node] = data[start]
            return
        mid = (start + end) // 2
        self._build(data, 2 * node + 1, start, mid)
        self._build(data, 2 * node + 2, mid + 1, end)
        self.tree[node] = self.tree[2 * node + 1] + self.tree[2 * node + 2]

    def update(self, idx, val):
        self._update(idx, val, 0, 0, self.n - 1)

    def _update(self, idx, val, node, start, end):
        if start == end:
            self.tree[node] = val
            return
        mid = (start + end) // 2
        if idx <= mid:
            self._update(idx, val, 2 * node + 1, start, mid)
        else:
            self._update(idx, val, 2 * node + 2, mid + 1, end)
        self.tree[node] = self.tree[2 * node + 1] + self.tree[2 * node + 2]

    def range_sum(self, left, right):
        return self._query(left, right, 0, 0, self.n - 1)

    def _query(self, left, right, node, start, end):
        if right < start or left > end:     # no overlap
            return 0
        if left <= start and end <= right:  # fully inside
            return self.tree[node]
        mid = (start + end) // 2            # partial overlap: split
        return (self._query(left, right, 2 * node + 1, start, mid)
                + self._query(left, right, 2 * node + 2, mid + 1, end))


if __name__ == "__main__":
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    assert st.range_sum(1, 3) == 15           # 3+5+7
    assert st.range_sum(0, 5) == 36           # whole array
    assert st.range_sum(2, 2) == 5            # single element
    st.update(1, 10)                          # 3 -> 10
    assert st.range_sum(1, 3) == 22           # 10+5+7
    assert st.range_sum(0, 0) == 1            # untouched element
    st.update(5, 0)                           # 11 -> 0; array now [1,10,5,7,9,0]
    assert st.range_sum(0, 5) == 32
    print("Segment Tree (Range Sum): all asserts passed")
