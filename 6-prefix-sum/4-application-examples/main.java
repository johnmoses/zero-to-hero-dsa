// Prefix Sum Applications (Subarray Sum Equals K) — see main.py for the full
// explanation and the PATTERN this teaches (prefix sums + a hash map of counts).

import java.util.HashMap;
import java.util.Map;

class PrefixSumApplications {

    static int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> seen = new HashMap<>();
        seen.put(0, 1); // empty prefix
        int running = 0, count = 0;
        for (int num : nums) {
            running += num;
            count += seen.getOrDefault(running - k, 0);
            seen.merge(running, 1, Integer::sum);
        }
        return count;
    }

    public static void main(String[] args) {
        assert subarraySum(new int[]{1, 1, 1}, 2) == 2;
        assert subarraySum(new int[]{1, 2, 3}, 3) == 2;
        assert subarraySum(new int[]{1, 2, 3}, 7) == 0;
        assert subarraySum(new int[]{}, 0) == 0;
        assert subarraySum(new int[]{3, 4, 7, 2, -3, 1, 4, 2}, 7) == 4;
        assert subarraySum(new int[]{0, 0, 0}, 0) == 6;
        System.out.println("Prefix Sum Applications: all asserts passed");
    }
}
