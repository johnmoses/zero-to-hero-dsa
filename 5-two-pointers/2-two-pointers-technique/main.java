// Two Pointers (opposite ends) — see main.py for the full explanation and the
// PATTERN this teaches (move two pointers inward on a sorted array).

class TwoPointersTechnique {

    // Returns the pair of indices {i, j} summing to target (i < j), or null.
    static int[] twoSumSorted(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int s = nums[lo] + nums[hi];
            if (s == target) {
                return new int[]{lo, hi};
            } else if (s < target) {
                lo++; // sum too small: drop the smallest value still in play
            } else {
                hi--; // sum too big: drop the largest value still in play
            }
        }
        return null;
    }

    private static boolean eq(int[] got, int i, int j) {
        return got != null && got[0] == i && got[1] == j;
    }

    public static void main(String[] args) {
        assert eq(twoSumSorted(new int[]{1, 2, 4, 7, 11}, 9), 1, 3);  // 2 + 7
        assert eq(twoSumSorted(new int[]{2, 3, 4}, 6), 0, 2);         // 2 + 4
        assert twoSumSorted(new int[]{1, 2, 3}, 7) == null;           // no pair
        assert eq(twoSumSorted(new int[]{1, 2}, 3), 0, 1);            // smallest array
        assert twoSumSorted(new int[]{5}, 5) == null;                 // single element
        assert twoSumSorted(new int[]{}, 0) == null;                  // empty
        assert eq(twoSumSorted(new int[]{-3, -1, 2, 4}, 1), 0, 3);    // -3 + 4 = 1
        assert eq(twoSumSorted(new int[]{1, 2, 3, 4, 6}, 10), 3, 4);  // far ends
        System.out.println("Two Pointers (opposite ends): all asserts passed");
    }
}
