// Sweep Line (Max Overlapping Intervals) — see main.py for the full explanation and
// the PATTERN this teaches (+1/-1 events, sort, sweep a running active count).

import java.util.*;

class SweepLineAlgorithms {

    static int maxOverlaps(int[][] intervals) {
        List<int[]> events = new ArrayList<>();
        for (int[] iv : intervals) {
            events.add(new int[]{iv[0], 1});   // start
            events.add(new int[]{iv[1], -1});  // end
        }
        // sort by position; at ties, -1 (end) before +1 (start)
        events.sort((a, b) -> a[0] != b[0] ? a[0] - b[0] : a[1] - b[1]);

        int active = 0, best = 0;
        for (int[] e : events) {
            active += e[1];
            best = Math.max(best, active);
        }
        return best;
    }

    public static void main(String[] args) {
        assert maxOverlaps(new int[][]{{1, 4}, {2, 5}, {3, 6}}) == 3;
        assert maxOverlaps(new int[][]{}) == 0;
        assert maxOverlaps(new int[][]{{1, 2}}) == 1;
        assert maxOverlaps(new int[][]{{1, 2}, {3, 4}}) == 1;
        assert maxOverlaps(new int[][]{{1, 2}, {2, 3}}) == 1;
        assert maxOverlaps(new int[][]{{1, 5}, {2, 3}, {4, 6}, {4, 5}}) == 3;
        System.out.println("Sweep Line (Max Overlaps): all asserts passed");
    }
}
