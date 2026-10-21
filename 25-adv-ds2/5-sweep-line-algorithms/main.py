"""
Sweep Line (Max Overlapping Intervals) — rebuild-it-cold walkthrough.

PATTERN:     Sweep Line — turn each interval into a +1 "start" and -1 "end" event,
             sort the events by position, then sweep left to right keeping a running
             count. The peak of that count is the answer.
WHEN TO USE: "max number of overlaps", min meeting rooms, skyline, point-in-ranges.
             Signal: many intervals, you care about how many are active at once.

PROBLEM: maximum number of intervals overlapping at any single point.
  [(1,4),(2,5),(3,6)] -> 3   (all three overlap near position 3-4)

KEY IDEA: a start adds 1 to the active count, an end subtracts 1. Process events in
  sorted order; the running total is how many intervals are active at that position.
  Track its maximum. TIE RULE: at the same position, process ENDS before STARTS so an
  interval that ends exactly where another begins isn't counted as overlapping.
  (Encoding events as (pos, +1) / (pos, -1) sorts -1 before +1 automatically.)
"""


def max_overlaps(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))   # +1 at a start
        events.append((end, -1))    # -1 at an end
    events.sort()                   # by position; at ties, -1 (end) sorts before +1

    active = 0
    best = 0
    for _, delta in events:
        active += delta
        best = max(best, active)
    return best


if __name__ == "__main__":
    assert max_overlaps([(1, 4), (2, 5), (3, 6)]) == 3     # all three overlap
    assert max_overlaps([]) == 0                            # no intervals
    assert max_overlaps([(1, 2)]) == 1                      # single interval
    assert max_overlaps([(1, 2), (3, 4)]) == 1             # disjoint
    assert max_overlaps([(1, 2), (2, 3)]) == 1             # touching, not overlapping
    assert max_overlaps([(1, 5), (2, 3), (4, 6), (4, 5)]) == 3  # peak in the middle
    print("Sweep Line (Max Overlaps): all asserts passed")
