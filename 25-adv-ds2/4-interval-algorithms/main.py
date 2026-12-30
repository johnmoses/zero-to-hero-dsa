"""
Interval Algorithms (Merge Intervals) — rebuild-it-cold walkthrough.

SCENARIO:    A calendar service has 1,500 meetings from several people. Merge them into the
             blocks of time when anyone is busy. Repeatedly searching for any two overlapping
             meetings to join compares every pair on every pass; sorting by start time puts
             all overlaps side by side so one pass finishes the job.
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


def scenario_demo():
    """Real-world scenario: merge 1,500 meetings into busy blocks."""
    import math
    import random
    rng = random.Random(26)
    meetings = []
    for _ in range(1500):
        start = rng.randrange(100_000)
        meetings.append((start, start + rng.randint(1, 120)))

    blocks, naive_checks, changed = list(meetings), 0, True
    while changed:                                           # obvious approach: join any overlapping pair, repeat
        changed = False
        i = 0
        while i < len(blocks):
            j = i + 1
            while j < len(blocks):
                naive_checks += 1
                a, b = blocks[i], blocks[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    blocks[i] = (min(a[0], b[0]), max(a[1], b[1]))
                    del blocks[j]
                    changed = True
                else:
                    j += 1
            i += 1
    assert sorted(blocks) == merge_intervals(meetings)       # same answer
    pattern_ops = len(meetings) * math.ceil(math.log2(len(meetings))) + len(meetings)   # sort + one pass
    assert naive_checks > 10 * pattern_ops
    print(f"measured: busy blocks = {len(blocks)} | pair checks = {naive_checks:,} | sort + one pass ~ {pattern_ops:,}")
    return {"n": len(meetings), "blocks": len(blocks), "naive": naive_checks, "pattern": pattern_ops}


if __name__ == "__main__":
    assert merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]) == [(1, 6), (8, 10), (15, 18)]
    assert merge_intervals([]) == []                              # empty
    assert merge_intervals([(1, 4)]) == [(1, 4)]                  # single interval
    assert merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]          # touching endpoints merge
    assert merge_intervals([(1, 10), (2, 3), (4, 5)]) == [(1, 10)]  # one swallows the rest
    assert merge_intervals([(5, 6), (1, 2)]) == [(1, 2), (5, 6)]  # unsorted input
    scenario_demo()
    print("Interval Algorithms (Merge Intervals): all asserts passed")
