// Hashing for O(1) Lookup — see main.py for the full explanation and the
// PATTERN this teaches (remember what you've seen; ask about the complement).

import java.util.HashMap;

class CommonHashProblems {

    // Returns the indices {i, j} summing to target, or null if no pair exists.
    static int[] twoSum(int[] nums, int target) {
        HashMap<Integer, Integer> seen = new HashMap<>(); // value -> index
        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];
            // Ask about the partner BEFORE recording ourselves.
            if (seen.containsKey(complement)) {
                return new int[]{seen.get(complement), i};
            }
            seen.put(nums[i], i);
        }
        return null;
    }

    private static boolean eq(int[] got, int i, int j) {
        return got != null && got[0] == i && got[1] == j;
    }

    public static void main(String[] args) {
        assert eq(twoSum(new int[]{2, 7, 11, 15}, 9), 0, 1);     // 2 + 7
        assert eq(twoSum(new int[]{3, 2, 4}, 6), 1, 2);          // 2 + 4
        assert eq(twoSum(new int[]{3, 3}, 6), 0, 1);             // two equal values
        assert twoSum(new int[]{1, 2, 3}, 7) == null;            // no pair
        assert twoSum(new int[]{}, 5) == null;                   // empty
        assert twoSum(new int[]{5}, 5) == null;                  // single element
        assert eq(twoSum(new int[]{-1, -2, -3, -4}, -6), 1, 3);  // negatives
        assert eq(twoSum(new int[]{0, 4, 3, 0}, 0), 0, 3);       // two zeros
        System.out.println("Hashing for O(1) Lookup: all asserts passed");
    }
}
