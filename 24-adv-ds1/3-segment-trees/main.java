// Segment Tree (Range Sum) — see main.py for the full explanation and the
// PATTERN this teaches (a tree over array ranges; O(log n) update and range query).

class SegmentTree {
    private final int n;
    private final long[] tree;

    SegmentTree(int[] data) {
        n = data.length;
        tree = new long[4 * Math.max(n, 1)];
        if (n > 0) build(data, 0, 0, n - 1);
    }

    private void build(int[] data, int node, int start, int end) {
        if (start == end) { tree[node] = data[start]; return; }
        int mid = (start + end) / 2;
        build(data, 2 * node + 1, start, mid);
        build(data, 2 * node + 2, mid + 1, end);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2];
    }

    void update(int idx, int val) { update(idx, val, 0, 0, n - 1); }

    private void update(int idx, int val, int node, int start, int end) {
        if (start == end) { tree[node] = val; return; }
        int mid = (start + end) / 2;
        if (idx <= mid) update(idx, val, 2 * node + 1, start, mid);
        else update(idx, val, 2 * node + 2, mid + 1, end);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2];
    }

    long rangeSum(int left, int right) { return query(left, right, 0, 0, n - 1); }

    private long query(int left, int right, int node, int start, int end) {
        if (right < start || left > end) return 0;
        if (left <= start && end <= right) return tree[node];
        int mid = (start + end) / 2;
        return query(left, right, 2 * node + 1, start, mid)
             + query(left, right, 2 * node + 2, mid + 1, end);
    }

    public static void main(String[] args) {
        SegmentTree st = new SegmentTree(new int[]{1, 3, 5, 7, 9, 11});
        assert st.rangeSum(1, 3) == 15;
        assert st.rangeSum(0, 5) == 36;
        assert st.rangeSum(2, 2) == 5;
        st.update(1, 10);
        assert st.rangeSum(1, 3) == 22;
        assert st.rangeSum(0, 0) == 1;
        st.update(5, 0); // array now [1,10,5,7,9,0]
        assert st.rangeSum(0, 5) == 32;
        System.out.println("Segment Tree (Range Sum): all asserts passed");
    }
}
