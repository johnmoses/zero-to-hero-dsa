"""
Difference Arrays — rebuild-it-cold walkthrough.

PATTERN:     Difference Array — the inverse of prefix sum. To add `val` across a whole
             RANGE [l, r] in O(1), record the change at the two boundaries only; a
             prefix sum at the end replays all the edits into the final array.
WHEN TO USE: MANY range updates, then read the result once (bus bookings, calendar
             load, "add X to every element in [l, r]" repeated). Signal: lots of
             range-add operations, few/one final read.

PROBLEM: apply range updates to a zero-initialized array of length n, then return it.
  n=5, ops: add 5 to [1,3]  ->  [0, 5, 5, 5, 0]

KEY IDEA: a range-add of `val` to [l, r] is "+val starts at l" and "stops after r".
  Store diff[l] += val and diff[r+1] -= val. Each update is O(1) regardless of range
  width. A single prefix sum over diff turns those boundary marks into the array:
  the +val persists from l onward until the -val cancels it past r.
"""


def range_updates(n, ops):
    diff = [0] * (n + 1)          # one extra slot so r+1 is always valid
    for l, r, val in ops:
        diff[l] += val            # the increase begins at l
        diff[r + 1] -= val        # ...and is undone just past r
    result = [0] * n
    running = 0
    for i in range(n):
        running += diff[i]        # prefix sum replays the edits
        result[i] = running
    return result


if __name__ == "__main__":
    assert range_updates(5, [(1, 3, 5)]) == [0, 5, 5, 5, 0]
    assert range_updates(5, []) == [0, 0, 0, 0, 0]              # no ops
    assert range_updates(4, [(0, 3, 2)]) == [2, 2, 2, 2]        # whole array
    assert range_updates(5, [(0, 1, 1), (3, 4, 2)]) == [1, 1, 0, 2, 2]  # disjoint
    assert range_updates(5, [(0, 2, 1), (1, 3, 1)]) == [1, 2, 2, 1, 0]  # overlapping
    assert range_updates(3, [(1, 1, 7)]) == [0, 7, 0]          # single cell
    print("Difference Arrays: all asserts passed")
