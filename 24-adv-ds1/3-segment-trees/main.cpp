// Segment Tree (Range Sum) — see main.py for the full explanation and the
// PATTERN this teaches (a tree over array ranges; O(log n) update and range query).

#include <iostream>
#include <vector>
#include <cassert>

class SegmentTree {
    int n;
    std::vector<long long> tree;

    void build(const std::vector<int>& data, int node, int start, int end) {
        if (start == end) { tree[node] = data[start]; return; }
        int mid = (start + end) / 2;
        build(data, 2 * node + 1, start, mid);
        build(data, 2 * node + 2, mid + 1, end);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2];
    }

    void update(int idx, int val, int node, int start, int end) {
        if (start == end) { tree[node] = val; return; }
        int mid = (start + end) / 2;
        if (idx <= mid) update(idx, val, 2 * node + 1, start, mid);
        else update(idx, val, 2 * node + 2, mid + 1, end);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2];
    }

    long long query(int left, int right, int node, int start, int end) {
        if (right < start || left > end) return 0;
        if (left <= start && end <= right) return tree[node];
        int mid = (start + end) / 2;
        return query(left, right, 2 * node + 1, start, mid)
             + query(left, right, 2 * node + 2, mid + 1, end);
    }

public:
    explicit SegmentTree(const std::vector<int>& data) : n((int) data.size()) {
        tree.assign(4 * (n > 0 ? n : 1), 0);
        if (n > 0) build(data, 0, 0, n - 1);
    }
    void update(int idx, int val) { update(idx, val, 0, 0, n - 1); }
    long long range_sum(int left, int right) { return query(left, right, 0, 0, n - 1); }
};

int main() {
    SegmentTree st({1, 3, 5, 7, 9, 11});
    assert(st.range_sum(1, 3) == 15);
    assert(st.range_sum(0, 5) == 36);
    assert(st.range_sum(2, 2) == 5);
    st.update(1, 10);
    assert(st.range_sum(1, 3) == 22);
    assert(st.range_sum(0, 0) == 1);
    st.update(5, 0); // array now [1,10,5,7,9,0]
    assert(st.range_sum(0, 5) == 32);
    std::cout << "Segment Tree (Range Sum): all asserts passed" << std::endl;
    return 0;
}
