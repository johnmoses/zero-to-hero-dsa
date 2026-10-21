"""
Interval Algorithms (Merge Intervals) — rebuild-it-cold walkthrough.

PATTERN:     Sort-then-sweep intervals — sort by start, then walk once, merging each
             interval into the previous whenever they touch/overlap.
WHEN TO USE: merge/insert/count overlapping ranges, free-time, meeting rooms. Signal:
             "intervals", "merge overlapping", "[start, end] ranges". Sorting is what
             makes a single linear pass sufficient.

PROBLEM: merge all overlapping intervals.
  [(1,3),(2,6),(8,10),(15,18)] -> [(1,6),(8,10),(15,18)]

KEY IDEA: after sorting by start, overlaps can only happen with the MOST RECENT kept
  interval. If the current start <= last end, they overlap -> extend last's end to the
  max of the two. Otherwise the current interval begins a new group. O(n log n) from
  the sort; the merge pass is O(n).
"""


def merge_intervals(intervals):
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:                       # overlaps the last kept interval
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))             # disjoint -> new group
    return merged


if __name__ == "__main__":
    assert merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]) == [(1, 6), (8, 10), (15, 18)]
    assert merge_intervals([]) == []                              # empty
    assert merge_intervals([(1, 4)]) == [(1, 4)]                  # single interval
    assert merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]          # touching endpoints merge
    assert merge_intervals([(1, 10), (2, 3), (4, 5)]) == [(1, 10)]  # one swallows the rest
    assert merge_intervals([(5, 6), (1, 2)]) == [(1, 2), (5, 6)]  # unsorted input
    print("Interval Algorithms (Merge Intervals): all asserts passed")
