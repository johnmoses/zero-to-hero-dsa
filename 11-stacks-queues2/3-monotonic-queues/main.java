// Monotonic Deque — see main.py for the full explanation and the
// PATTERN this teaches (a sorted deque; its front is the current window's max).

import java.util.ArrayList;
import java.util.List;
import java.util.Deque;
import java.util.ArrayDeque;

class MonotonicQueues {

    static List<Integer> maxSlidingWindow(int[] nums, int k) {
        Deque<Integer> dq = new ArrayDeque<>(); // indices, values decreasing
        List<Integer> result = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) {
            while (!dq.isEmpty() && nums[dq.peekLast()] < nums[i]) {
                dq.pollLast();
            }
            dq.addLast(i);
            if (dq.peekFirst() == i - k) {
                dq.pollFirst();
            }
            if (i >= k - 1) {
                result.add(nums[dq.peekFirst()]);
            }
        }
        return result;
    }

    public static void main(String[] args) {
        assert maxSlidingWindow(new int[]{1, 3, -1, -3, 5, 3, 6, 7}, 3).equals(List.of(3, 3, 5, 5, 6, 7));
        assert maxSlidingWindow(new int[]{1, 2, 3, 4}, 2).equals(List.of(2, 3, 4));
        assert maxSlidingWindow(new int[]{4, 3, 2, 1}, 2).equals(List.of(4, 3, 2));
        assert maxSlidingWindow(new int[]{5, 5, 5}, 2).equals(List.of(5, 5));
        assert maxSlidingWindow(new int[]{7}, 1).equals(List.of(7));
        assert maxSlidingWindow(new int[]{2, 1, 3}, 3).equals(List.of(3));
        System.out.println("Monotonic Deque: all asserts passed");
    }
}
