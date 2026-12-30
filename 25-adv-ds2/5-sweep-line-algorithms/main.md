# Sweep Line (Max Overlapping Intervals)

`TIER: 1` · **Pattern:** Sweep Line · **Tags:** Array, Sorting, Intervals

## A real-world problem
A conference has **2,000 sessions** with fixed start and end times. How many rooms are needed at the busiest moment? Here: **24**.
**Obvious approach:** for every session start, count how many sessions are running at that moment. That is **4,000,000 checks**.
**Why it breaks:** every start rescans all sessions, even though the number running only changes when a session starts or ends.
**The tool:** turn each session into two events, +1 at its start and -1 at its end. Sort the events and sweep, keeping a running count. The largest count is the answer. That is about **52,000 steps**, dominated by the sort.
**Same idea elsewhere:** minimum meeting rooms, peak concurrent users from a login log, skyline problems, counting overlapping bookings.
`python main.py` prints the measured numbers.
## Problem

Maximum number of intervals overlapping at any single point.

```
[(1,4),(2,5),(3,6)] -> 3
```

## When to use this pattern

"Max number of overlaps", min meeting rooms, skyline, point-in-ranges. Signal: many
intervals, you care how many are active at once.

## Key idea

Each interval becomes a `+1` start and `-1` end event; sort by position (ends before
starts at ties) and sweep a running count, tracking its peak. See
[`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
