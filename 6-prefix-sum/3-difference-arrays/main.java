// Difference Arrays — see main.py for the full explanation and the
// PATTERN this teaches (mark range edits at boundaries; one prefix sum replays them).

import java.util.Arrays;

class DifferenceArrays {

    // ops: each row is {l, r, val} meaning "add val to every index in [l, r]".
    static int[] rangeUpdates(int n, int[][] ops) {
        int[] diff = new int[n + 1];
        for (int[] op : ops) {
            diff[op[0]] += op[2];       // increase begins at l
            diff[op[1] + 1] -= op[2];   // ...undone just past r
        }
        int[] result = new int[n];
        int running = 0;
        for (int i = 0; i < n; i++) {
            running += diff[i];
            result[i] = running;
        }
        return result;
    }

    public static void main(String[] args) {
        assert Arrays.equals(rangeUpdates(5, new int[][]{{1, 3, 5}}), new int[]{0, 5, 5, 5, 0});
        assert Arrays.equals(rangeUpdates(5, new int[][]{}), new int[]{0, 0, 0, 0, 0});
        assert Arrays.equals(rangeUpdates(4, new int[][]{{0, 3, 2}}), new int[]{2, 2, 2, 2});
        assert Arrays.equals(rangeUpdates(5, new int[][]{{0, 1, 1}, {3, 4, 2}}), new int[]{1, 1, 0, 2, 2});
        assert Arrays.equals(rangeUpdates(5, new int[][]{{0, 2, 1}, {1, 3, 1}}), new int[]{1, 2, 2, 1, 0});
        assert Arrays.equals(rangeUpdates(3, new int[][]{{1, 1, 7}}), new int[]{0, 7, 0});
        System.out.println("Difference Arrays: all asserts passed");
    }
}
