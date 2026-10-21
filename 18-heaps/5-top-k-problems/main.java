// Top-K Elements — see main.py for the full explanation and the
// PATTERN this teaches (a size-k min-heap keeps the best candidates; evict the root).

import java.util.Arrays;
import java.util.PriorityQueue;

class TopKElements {

    // Returns the k largest values of nums, sorted ascending.
    static int[] findTopKElements(int[] nums, int k) {
        if (k <= 0) return new int[0];
        PriorityQueue<Integer> minHeap = new PriorityQueue<>(); // root = smallest kept
        for (int num : nums) {
            if (minHeap.size() < k) {
                minHeap.add(num);
            } else if (num > minHeap.peek()) { // beats the weakest kept value
                minHeap.poll();
                minHeap.add(num);
            }
        }
        int[] result = new int[minHeap.size()];
        for (int i = 0; i < result.length; i++) result[i] = minHeap.poll();
        Arrays.sort(result); // deterministic order
        return result;
    }

    public static void main(String[] args) {
        assert Arrays.equals(findTopKElements(new int[]{3, 1, 4, 1, 5, 9, 2, 6, 5}, 3), new int[]{5, 6, 9});
        assert Arrays.equals(findTopKElements(new int[]{1, 2, 3}, 1), new int[]{3});
        assert Arrays.equals(findTopKElements(new int[]{5, 4, 3, 2, 1}, 5), new int[]{1, 2, 3, 4, 5});
        assert Arrays.equals(findTopKElements(new int[]{4, 4, 4}, 2), new int[]{4, 4});
        assert Arrays.equals(findTopKElements(new int[]{1, 2}, 0), new int[]{});
        assert Arrays.equals(findTopKElements(new int[]{-5, -1, -3}, 2), new int[]{-3, -1});
        System.out.println("Top-K Elements: all asserts passed");
    }
}
