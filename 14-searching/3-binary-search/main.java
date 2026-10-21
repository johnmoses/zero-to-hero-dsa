// Binary Search on Index — see main.py for the full explanation and the
// PATTERN this teaches (halve a sorted search space each step).

class BinarySearch {

    static int binarySearch(int[] nums, int target) {
        int low = 0, high = nums.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2; // avoids int overflow
            if (nums[mid] == target) {
                return mid;
            } else if (nums[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        assert binarySearch(new int[]{1, 2, 3, 4, 5, 6, 7}, 4) == 3; // middle-ish
        assert binarySearch(new int[]{1, 2, 3, 4, 5}, 1) == 0;       // first
        assert binarySearch(new int[]{1, 2, 3, 4, 5}, 5) == 4;       // last
        assert binarySearch(new int[]{1, 2, 3}, 9) == -1;            // above range
        assert binarySearch(new int[]{1, 2, 3}, 0) == -1;            // below range
        assert binarySearch(new int[]{}, 1) == -1;                   // empty
        assert binarySearch(new int[]{42}, 42) == 0;                 // single hit
        assert binarySearch(new int[]{42}, 7) == -1;                 // single miss
        System.out.println("Binary Search on Index: all asserts passed");
    }
}
