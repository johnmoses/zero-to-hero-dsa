"""
Fast & Slow Pointers — rebuild-it-cold walkthrough.

PATTERN:     Two pointers over a linked structure moving at DIFFERENT speeds (slow +1,
             fast +2). Their relative motion reveals structure in one pass, O(1) space.
WHEN TO USE: linked list / sequence where you need the middle, the k-th-from-end, or
             to detect a cycle without extra memory. Signal words: "find the middle",
             "detect a cycle", "without using extra space", "in one pass".

TWO CLASSIC USES
  find_middle(head): fast moves twice as fast, so when fast hits the end, slow is at
    the middle. (For even length, slow lands on the SECOND of the two middle nodes.)
  has_cycle(head): if there's a loop, the fast pointer eventually laps the slow one
    and they collide. No loop -> fast runs off the end. (Floyd's tortoise & hare.)

KEY IDEA: speed difference. Over k steps slow advances k, fast advances 2k, so the
  gap grows by 1 each step. That lets a single linear walk expose the midpoint, and
  inside a cycle the gap wraps around and forces a meeting.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(values):
    """Helper: build a non-cyclic list from values, return its head."""
    head = tail = None
    for v in values:
        node = Node(v)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            tail = node
    return head


def find_middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next       # +1
        fast = fast.next.next  # +2
    return slow                # at (second) middle when fast falls off the end


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:       # fast lapped slow -> there is a loop
            return True
    return False               # fast reached the end -> no loop


if __name__ == "__main__":
    # find_middle
    assert find_middle(build([1, 2, 3, 4, 5])).data == 3   # odd length -> true middle
    assert find_middle(build([1, 2, 3, 4])).data == 3      # even -> second middle
    assert find_middle(build([1])).data == 1               # single node
    assert find_middle(build([1, 2])).data == 2            # two nodes -> second

    # has_cycle
    assert has_cycle(build([1, 2, 3])) is False            # straight list
    assert has_cycle(None) is False                        # empty list

    looped = build([1, 2, 3, 4])
    looped.next.next.next.next = looped.next               # 4 -> 2, make a cycle
    assert has_cycle(looped) is True

    print("Fast & Slow Pointers: all asserts passed")
