// Fixed-Size Sliding Window — see main.py for the full explanation and the
// PATTERN this teaches (slide a width-k window, add-one/drop-one in O(1)).

class FixedSizeSlidingWindow {

    static int maxSumSubarray(int[] nums, int k) {
        int windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += nums[i]; // first window, computed once
        }
        int maxSum = windowSum;

        for (int i = k; i < nums.length; i++) {
            // O(1) update: add the entering element, drop the leaving one.
            windowSum += nums[i] - nums[i - k];
            maxSum = Math.max(maxSum, windowSum);
        }
        return maxSum;
    }

    public static void main(String[] args) {
        assert maxSumSubarray(new int[]{2, 1, 5, 1, 3, 2}, 3) == 9;  // [5,1,3]
        assert maxSumSubarray(new int[]{1, 2, 3, 4}, 2) == 7;        // [3,4]
        assert maxSumSubarray(new int[]{5, 5, 5}, 3) == 15;          // k == len
        assert maxSumSubarray(new int[]{4, 2, 1, 7}, 1) == 7;        // k == 1
        assert maxSumSubarray(new int[]{-1, -2, -3, -4}, 2) == -3;   // all negative
        assert maxSumSubarray(new int[]{3, 1, 2, 1, 3}, 2) == 4;     // first max wins
        System.out.println("Fixed-Size Sliding Window: all asserts passed");
    }
}
