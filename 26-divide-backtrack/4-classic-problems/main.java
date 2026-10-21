// Classic D&C (Quickselect — kth smallest) — see main.py for the full explanation
// and the PATTERN this teaches (partition, then recurse into only one half).

class ClassicProblems {

    // Returns the kth smallest (1-based), or Integer.MIN_VALUE if k is out of range.
    static int quickselect(int[] nums, int k) {
        int[] arr = nums.clone();
        int target = k - 1, lo = 0, hi = arr.length - 1;
        if (target < 0 || target >= arr.length) return Integer.MIN_VALUE;
        while (lo <= hi) {
            int p = partition(arr, lo, hi);
            if (p == target) return arr[p];
            else if (p < target) lo = p + 1;
            else hi = p - 1;
        }
        return Integer.MIN_VALUE;
    }

    private static int partition(int[] arr, int lo, int hi) {
        int pivot = arr[hi], i = lo;
        for (int j = lo; j < hi; j++) {
            if (arr[j] < pivot) { int t = arr[i]; arr[i] = arr[j]; arr[j] = t; i++; }
        }
        int t = arr[i]; arr[i] = arr[hi]; arr[hi] = t;
        return i;
    }

    public static void main(String[] args) {
        assert quickselect(new int[]{7, 10, 4, 3, 20, 15}, 3) == 7;
        assert quickselect(new int[]{7, 10, 4, 3, 20, 15}, 1) == 3;
        assert quickselect(new int[]{7, 10, 4, 3, 20, 15}, 6) == 20;
        assert quickselect(new int[]{5}, 1) == 5;
        assert quickselect(new int[]{3, 1, 2}, 2) == 2;
        assert quickselect(new int[]{4, 4, 4, 4}, 2) == 4;
        assert quickselect(new int[]{1, 2, 3}, 5) == Integer.MIN_VALUE;
        System.out.println("Classic D&C (Quickselect): all asserts passed");
    }
}
