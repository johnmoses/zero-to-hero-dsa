// Kadane's Maximum Subarray — see main.py for the full explanation and the
// PATTERN this teaches (Running-State DP: extend vs. restart).

class KadaneMaximumSubarray {

    static int maxSubarraySum(int[] nums) {
        // Empty input: no subarray to sum. Return 0 by this repo's contract.
        if (nums.length == 0) {
            return 0;
        }

        // Seed with nums[0], not 0, so all-negative inputs return the least-bad
        // single element instead of a spurious 0.
        int bestEndingHere = nums[0]; // best sum of a run ending at the current index
        int bestSoFar = nums[0];      // best sum seen anywhere so far (the answer)

        for (int i = 1; i < nums.length; i++) {
            int x = nums[i];
            // The decision: extend the previous run, or restart fresh at x.
            bestEndingHere = Math.max(x, bestEndingHere + x);
            bestSoFar = Math.max(bestSoFar, bestEndingHere);
        }

        return bestSoFar;
    }

    public static void main(String[] args) {
        assert maxSubarraySum(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}) == 6; // classic: [4,-1,2,1]
        assert maxSubarraySum(new int[]{1, 2, 3}) == 6;                       // all positive
        assert maxSubarraySum(new int[]{-3, -1, -2}) == -1;                   // all negative
        assert maxSubarraySum(new int[]{5}) == 5;                             // single element
        assert maxSubarraySum(new int[]{-5}) == -5;                           // single negative
        assert maxSubarraySum(new int[]{4, -1, 2, 1}) == 6;                   // winning run alone
        assert maxSubarraySum(new int[]{-1, -2, -3, 10}) == 10;               // restart wins
        assert maxSubarraySum(new int[]{}) == 0;                              // empty -> 0
        System.out.println("Kadane's Maximum Subarray: all asserts passed");
    }
}
