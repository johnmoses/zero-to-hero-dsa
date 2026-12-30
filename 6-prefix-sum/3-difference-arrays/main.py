"""
Difference Arrays — rebuild-it-cold walkthrough.

SCENARIO:    A retailer applies 1,000 promotions, each covering a range of 10,000 sorted
             product ids. How many promotions apply to each product? Adding to every product
             in every range repeats work proportional to the range lengths; a difference array
             records only the two ends of each range and sums once at the end.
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


def scenario_demo():
    """Real-world scenario: how many promotions apply to each product."""
    import random
    rng = random.Random(8)
    n, num_ops = 10_000, 1000
    ops = []
    for _ in range(num_ops):
        left = rng.randrange(n)
        ops.append((left, rng.randrange(left, n), rng.randint(1, 5)))   # (first id, last id, discount points)

    naive, naive_ops = [0] * n, 0
    for left, right, value in ops:                          # obvious approach: touch every product
        for i in range(left, right + 1):
            naive[i] += value
            naive_ops += 1

    assert range_updates(n, ops) == naive                   # same answer
    pattern_ops = 2 * num_ops + n                           # two edits per promotion + one pass
    assert naive_ops > 100 * pattern_ops
    print(f"measured: naive increments = {naive_ops:,} | difference array = {pattern_ops:,}")
    return {"n": n, "ops": num_ops, "naive": naive_ops, "pattern": pattern_ops}


if __name__ == "__main__":
    assert range_updates(5, [(1, 3, 5)]) == [0, 5, 5, 5, 0]
    assert range_updates(5, []) == [0, 0, 0, 0, 0]              # no ops
    assert range_updates(4, [(0, 3, 2)]) == [2, 2, 2, 2]        # whole array
    assert range_updates(5, [(0, 1, 1), (3, 4, 2)]) == [1, 1, 0, 2, 2]  # disjoint
    assert range_updates(5, [(0, 2, 1), (1, 3, 1)]) == [1, 2, 2, 1, 0]  # overlapping
    assert range_updates(3, [(1, 1, 7)]) == [0, 7, 0]          # single cell
    scenario_demo()
    print("Difference Arrays: all asserts passed")
