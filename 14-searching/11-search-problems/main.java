// Binary Search on the Answer — see main.py for the full explanation and the
// PATTERN this teaches (binary-search the range of answers via a monotonic check).

class SearchProblems {

    static long hoursNeeded(int[] piles, int speed) {
        long hours = 0;
        for (int p : piles) {
            hours += (p + speed - 1) / speed; // ceil(p / speed)
        }
        return hours;
    }

    static int minEatingSpeed(int[] piles, int h) {
        int lo = 1, hi = 0;
        for (int p : piles) hi = Math.max(hi, p);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (hoursNeeded(piles, mid) <= h) {
                hi = mid;      // feasible -> try slower
            } else {
                lo = mid + 1;  // too slow -> speed up
            }
        }
        return lo;
    }

    public static void main(String[] args) {
        assert minEatingSpeed(new int[]{3, 6, 7, 11}, 8) == 4;
        assert minEatingSpeed(new int[]{30, 11, 23, 4, 20}, 5) == 30;
        assert minEatingSpeed(new int[]{30, 11, 23, 4, 20}, 6) == 23;
        assert minEatingSpeed(new int[]{1}, 1) == 1;
        assert minEatingSpeed(new int[]{1000000000}, 2) == 500000000;
        assert minEatingSpeed(new int[]{4, 4, 4}, 3) == 4;
        System.out.println("Binary Search on the Answer: all asserts passed");
    }
}
