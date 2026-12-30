"""
Monotonic Stack Applications (Daily Temperatures) — rebuild-it-cold walkthrough.

SCENARIO:    A weather service has 3,000 days of data from a long cooling trend. For each day,
             how many days until a warmer day? Scanning forward from every day walks almost
             to the end each time; a stack of days still waiting for something warmer answers
             all of them in one pass. (The full walkthrough is in 11-stacks-queues2.)
PATTERN:     Monotonic Stack. This is an APPLICATION showing the pattern's range; the
             full walkthrough is the canonical home at 11-stacks-queues2/2-monotonic-stacks.
WHEN TO USE: same signals as next-greater-element — nearest item on one side that
             beats the current one. Here the answer is a DISTANCE, not the value.

PROBLEM (daily temperatures): for each day, how many days until a warmer one? 0 if none.
  [73,74,75,71,69,72,76,73] -> [1,1,4,2,1,1,0,0]

KEY IDEA: identical mechanics to next-greater-element, but we store the index gap
  instead of the value. The stack holds days still waiting for a warmer day; when a
  warmer day arrives, it resolves them with the difference in indices.
"""


def daily_temperatures(temps):
    result = [0] * len(temps)
    stack = []  # indices of days still awaiting a warmer day; temps decreasing
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            prev = stack.pop()
            result[prev] = i - prev   # distance to the warmer day
        stack.append(i)
    return result


def scenario_demo():
    """Real-world scenario: days until a warmer day, for 3,000 days of a cooling trend."""
    import random
    rng = random.Random(28)
    n = 3000
    temps = [200_000 - 10 * i + rng.randint(-3, 3) for i in range(n)]   # a steady cooling trend

    waits, naive_ops = [], 0
    for i in range(n):                                       # obvious approach: scan forward
        wait = 0
        for j in range(i + 1, n):
            naive_ops += 1
            if temps[j] > temps[i]:
                wait = j - i
                break
        waits.append(wait)

    assert daily_temperatures(temps) == waits                # same answer
    stack_ops = 2 * n
    assert naive_ops > 100 * stack_ops
    print(f"measured: forward-scan comparisons = {naive_ops:,} | stack <= {stack_ops:,} pushes and pops")
    return {"n": n, "naive": naive_ops, "pattern": stack_ops}


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]   # always warmer next
    assert daily_temperatures([60, 50, 40, 30]) == [0, 0, 0, 0]   # never warmer
    assert daily_temperatures([50]) == [0]                        # single day
    assert daily_temperatures([]) == []                           # empty
    assert daily_temperatures([40, 40, 40]) == [0, 0, 0]          # equal: not warmer
    scenario_demo()
    print("Monotonic Stack Applications: all asserts passed")
