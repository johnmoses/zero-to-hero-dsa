// Fenwick Tree / Binary Indexed Tree — see main.py for the full explanation and the
// PATTERN this teaches (lowest-set-bit jumps give O(log n) update and prefix sum).

class FenwickTree {
    private final int size;
    private final long[] tree;

    FenwickTree(int size) {
        this.size = size;
        this.tree = new long[size + 1]; // 1-indexed
    }

    void update(int idx, int delta) {
        while (idx <= size) {
            tree[idx] += delta;
            idx += idx & (-idx); // next block covering idx
        }
    }

    long prefixSum(int idx) {
        long result = 0;
        while (idx > 0) {
            result += tree[idx];
            idx -= idx & (-idx); // previous disjoint block
        }
        return result;
    }

    long rangeSum(int left, int right) { return prefixSum(right) - prefixSum(left - 1); }

    static FenwickTree build(int[] data) {
        FenwickTree ft = new FenwickTree(data.length);
        for (int i = 0; i < data.length; i++) ft.update(i + 1, data[i]);
        return ft;
    }

    public static void main(String[] args) {
        FenwickTree ft = build(new int[]{1, 3, 5, 7, 9, 11});
        assert ft.prefixSum(3) == 9;
        assert ft.prefixSum(6) == 36;
        assert ft.rangeSum(2, 4) == 15;
        ft.update(3, 2);
        assert ft.prefixSum(3) == 11;
        assert ft.rangeSum(3, 3) == 7;
        assert ft.prefixSum(0) == 0;
        System.out.println("Fenwick Tree (BIT): all asserts passed");
    }
}
