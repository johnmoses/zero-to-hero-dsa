// Interval Algorithms (Merge Intervals) — see main.py for the full explanation and
// the PATTERN this teaches (sort by start, then merge into the most recent interval).

import java.util.*;

class IntervalAlgorithms {

    static int[][] mergeIntervals(int[][] intervals) {
        if (intervals.length == 0) return new int[0][];
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        List<int[]> merged = new ArrayList<>();
        merged.add(intervals[0].clone());
        for (int i = 1; i < intervals.length; i++) {
            int[] last = merged.get(merged.size() - 1);
            if (intervals[i][0] <= last[1]) {
                last[1] = Math.max(last[1], intervals[i][1]); // overlap: extend
            } else {
                merged.add(intervals[i].clone());             // disjoint: new group
            }
        }
        return merged.toArray(new int[0][]);
    }

    public static void main(String[] args) {
        assert Arrays.deepEquals(mergeIntervals(new int[][]{{1, 3}, {2, 6}, {8, 10}, {15, 18}}),
                                 new int[][]{{1, 6}, {8, 10}, {15, 18}});
        assert Arrays.deepEquals(mergeIntervals(new int[][]{}), new int[0][]);
        assert Arrays.deepEquals(mergeIntervals(new int[][]{{1, 4}}), new int[][]{{1, 4}});
        assert Arrays.deepEquals(mergeIntervals(new int[][]{{1, 4}, {4, 5}}), new int[][]{{1, 5}});
        assert Arrays.deepEquals(mergeIntervals(new int[][]{{1, 10}, {2, 3}, {4, 5}}), new int[][]{{1, 10}});
        assert Arrays.deepEquals(mergeIntervals(new int[][]{{5, 6}, {1, 2}}), new int[][]{{1, 2}, {5, 6}});
        System.out.println("Interval Algorithms (Merge Intervals): all asserts passed");
    }
}
