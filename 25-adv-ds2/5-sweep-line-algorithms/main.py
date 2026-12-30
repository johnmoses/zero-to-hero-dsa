"""
Sweep Line (Max Overlapping Intervals) — rebuild-it-cold walkthrough.

SCENARIO:    A conference has 2,000 sessions with fixed start and end times. How many rooms
             must be open at the busiest moment? Counting, for every session start, how many
             other sessions are running costs one pass per session; a sweep over sorted
             start and end events keeps a running count and visits every event once.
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


def scenario_demo():
    """Real-world scenario: how many rooms does a 2,000-session conference need?"""
    import math
    import random
    rng = random.Random(27)
    sessions = []
    for _ in range(2000):
        start = rng.randrange(50_000)
        sessions.append((start, start + rng.randint(1, 600)))

    naive_best, naive_checks = 0, 0
    for start, _ in sessions:                                # obvious approach: count who is running at each start
        running = 0
        for s, e in sessions:
            naive_checks += 1
            if s <= start < e:
                running += 1
        naive_best = max(naive_best, running)

    assert max_overlaps(sessions) == naive_best              # same answer
    events = 2 * len(sessions)
    pattern_ops = events * math.ceil(math.log2(events)) + events   # sort the events, then one pass
    assert naive_checks > 100 * pattern_ops // 10
    print(f"measured: rooms needed = {naive_best} | pairwise checks = {naive_checks:,} | sweep ~ {pattern_ops:,}")
    return {"n": len(sessions), "rooms": naive_best, "naive": naive_checks, "pattern": pattern_ops}


if __name__ == "__main__":
    assert max_overlaps([(1, 4), (2, 5), (3, 6)]) == 3     # all three overlap
    assert max_overlaps([]) == 0                            # no intervals
    assert max_overlaps([(1, 2)]) == 1                      # single interval
    assert max_overlaps([(1, 2), (3, 4)]) == 1             # disjoint
    assert max_overlaps([(1, 2), (2, 3)]) == 1             # touching, not overlapping
    assert max_overlaps([(1, 5), (2, 3), (4, 6), (4, 5)]) == 3  # peak in the middle
    scenario_demo()
    print("Sweep Line (Max Overlaps): all asserts passed")
