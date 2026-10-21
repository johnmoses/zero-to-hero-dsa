// Monotonic Stack — see main.py for the full explanation and the
// PATTERN this teaches (a sorted stack; a new element resolves waiting items).

import java.util.Arrays;
import java.util.Deque;
import java.util.ArrayDeque;

class MonotonicStacks {

    static int[] nextGreaterElements(int[] nums) {
        int[] result = new int[nums.length];
        Arrays.fill(result, -1);
        Deque<Integer> stack = new ArrayDeque<>(); // indices, values decreasing
        for (int i = 0; i < nums.length; i++) {
            while (!stack.isEmpty() && nums[stack.peek()] < nums[i]) {
                result[stack.pop()] = nums[i];
            }
            stack.push(i);
        }
        return result;
    }

    public static void main(String[] args) {
        assert Arrays.equals(nextGreaterElements(new int[]{2, 1, 2, 4, 3}), new int[]{4, 2, 4, -1, -1});
        assert Arrays.equals(nextGreaterElements(new int[]{1, 2, 3, 4}), new int[]{2, 3, 4, -1});
        assert Arrays.equals(nextGreaterElements(new int[]{4, 3, 2, 1}), new int[]{-1, -1, -1, -1});
        assert Arrays.equals(nextGreaterElements(new int[]{5}), new int[]{-1});
        assert Arrays.equals(nextGreaterElements(new int[]{}), new int[]{});
        assert Arrays.equals(nextGreaterElements(new int[]{2, 2, 2}), new int[]{-1, -1, -1});
        System.out.println("Monotonic Stack: all asserts passed");
    }
}
