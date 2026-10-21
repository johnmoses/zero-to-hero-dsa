// Variable-Size Sliding Window — see main.py for the full explanation and the
// PATTERN this teaches (grow to become valid, shrink to stay minimal).

class VariableSizeSlidingWindow {

    static int minSubarrayLen(int target, int[] nums) {
        int start = 0;
        int currSum = 0;
        int minLen = Integer.MAX_VALUE; // "no valid window found yet"

        for (int end = 0; end < nums.length; end++) {
            currSum += nums[end]; // element entering on the right

            // Valid window: shrink from the left while it stays valid.
            while (currSum >= target) {
                minLen = Math.min(minLen, end - start + 1);
                currSum -= nums[start]; // element leaving on the left
                start++;
            }
        }
        return minLen == Integer.MAX_VALUE ? 0 : minLen;
    }

    public static void main(String[] args) {
        assert minSubarrayLen(7, new int[]{2, 3, 1, 2, 4, 3}) == 2; // [4,3]
        assert minSubarrayLen(4, new int[]{1, 4, 4}) == 1;          // single element
        assert minSubarrayLen(11, new int[]{1, 1, 1}) == 0;         // never reaches
        assert minSubarrayLen(6, new int[]{10}) == 1;               // one big element
        assert minSubarrayLen(100, new int[]{}) == 0;               // empty
        assert minSubarrayLen(8, new int[]{1, 2, 3, 4, 5}) == 2;    // len 2
        assert minSubarrayLen(15, new int[]{1, 2, 3, 4, 5}) == 5;   // whole array
        System.out.println("Variable-Size Sliding Window: all asserts passed");
    }
}
