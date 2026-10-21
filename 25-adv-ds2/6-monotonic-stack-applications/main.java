// Monotonic Stack Applications (Daily Temperatures) — Monotonic Stack pattern.
// Full PATTERN walkthrough: ../../11-stacks-queues2/2-monotonic-stacks (and main.py here).

import java.util.Arrays;
import java.util.Deque;
import java.util.ArrayDeque;

class MonotonicStackApplications {

    static int[] dailyTemperatures(int[] temps) {
        int[] result = new int[temps.length];
        Deque<Integer> stack = new ArrayDeque<>(); // indices awaiting a warmer day
        for (int i = 0; i < temps.length; i++) {
            while (!stack.isEmpty() && temps[stack.peek()] < temps[i]) {
                int prev = stack.pop();
                result[prev] = i - prev; // distance to the warmer day
            }
            stack.push(i);
        }
        return result;
    }

    public static void main(String[] args) {
        assert Arrays.equals(dailyTemperatures(new int[]{73, 74, 75, 71, 69, 72, 76, 73}),
                             new int[]{1, 1, 4, 2, 1, 1, 0, 0});
        assert Arrays.equals(dailyTemperatures(new int[]{30, 40, 50, 60}), new int[]{1, 1, 1, 0});
        assert Arrays.equals(dailyTemperatures(new int[]{60, 50, 40, 30}), new int[]{0, 0, 0, 0});
        assert Arrays.equals(dailyTemperatures(new int[]{50}), new int[]{0});
        assert Arrays.equals(dailyTemperatures(new int[]{}), new int[]{});
        assert Arrays.equals(dailyTemperatures(new int[]{40, 40, 40}), new int[]{0, 0, 0});
        System.out.println("Monotonic Stack Applications: all asserts passed");
    }
}
