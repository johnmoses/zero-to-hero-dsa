"""
Monotonic Stack — rebuild-it-cold walkthrough.

SCENARIO:    A stock's price fell almost every day for years. For each day, when is the next
             day with a higher price? Scanning forward from each day walks almost to the end
             every time; a stack of "still waiting" days answers all of them in one pass.
PATTERN:     keep a stack whose values stay in sorted order (here: decreasing). When
             a new element breaks the order, popping resolves answers for the popped
             items. Each index is pushed and popped once -> O(n).
WHEN TO USE: "next/previous greater or smaller element", stock spans, daily
             temperatures, largest rectangle in a histogram. Signal: for each item
             you need the nearest item on one side that beats it.

PROBLEM (next greater element): for each index, the first value to its RIGHT that is
  strictly greater, or -1 if none.
  [2,1,2,4,3] -> [4,2,4,-1,-1]

KEY IDEA: the stack holds indices still WAITING for a greater element, kept
  decreasing by value. A new value `num` is the answer for every waiting index whose
  value it exceeds — pop and fill those, then push the new index to wait its turn.
"""


def next_greater_elements(nums):
    result = [-1] * len(nums)
    stack = []  # indices with no greater element seen yet; values decreasing
    for i, num in enumerate(nums):
        # num resolves every waiting index whose value is smaller than num.
        while stack and nums[stack[-1]] < num:
            result[stack.pop()] = num
        stack.append(i)  # i now waits for its own next-greater
    return result


def scenario_demo():
    """Real-world scenario: for each day, the next day's higher price."""
    import random
    rng = random.Random(10)
    n = 5000
    prices = [100_000 - 10 * i + rng.randint(-3, 3) for i in range(n)]   # a long sell-off

    answers, naive_ops = [], 0
    for i in range(n):                                       # obvious approach: scan forward
        nxt = -1
        for j in range(i + 1, n):
            naive_ops += 1
            if prices[j] > prices[i]:
                nxt = prices[j]
                break
        answers.append(nxt)

    assert next_greater_elements(prices) == answers          # same answer
    stack_ops = 2 * n                                        # each day is pushed once and popped once
    assert naive_ops > 100 * stack_ops
    print(f"measured: forward-scan comparisons = {naive_ops:,} | stack <= {stack_ops:,} pushes and pops")
    return {"n": n, "naive": naive_ops, "pattern": stack_ops}


if __name__ == "__main__":
    assert next_greater_elements([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_elements([1, 2, 3, 4]) == [2, 3, 4, -1]   # strictly increasing
    assert next_greater_elements([4, 3, 2, 1]) == [-1, -1, -1, -1]  # decreasing: none
    assert next_greater_elements([5]) == [-1]                     # single element
    assert next_greater_elements([]) == []                        # empty
    assert next_greater_elements([2, 2, 2]) == [-1, -1, -1]       # equal: not strictly greater
    scenario_demo()
    print("Monotonic Stack: all asserts passed")
