"""
Cycle Detection (Floyd's) — rebuild-it-cold walkthrough.

PATTERN:     Fast & Slow Pointers. This is the cycle-detection application; the FULL
             pattern walkthrough lives at 8-linked-lists1/3-fast-and-slow-pointers.
WHEN TO USE: "does this linked list / functional sequence loop?" in O(1) space.

PROBLEM: return True iff the list contains a cycle.
  1 -> 2 -> 3 -> (back to 2)  -> True        1 -> 2 -> 3 -> None -> False

KEY IDEA: slow +1, fast +2. If a loop exists, fast eventually laps slow and they
  meet; if not, fast runs off the end. See the canonical home for why this works.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(values):
    head = tail = None
    for v in values:
        node = Node(v)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            tail = node
    return head


def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


if __name__ == "__main__":
    assert detect_cycle(build([1, 2, 3])) is False     # straight list
    assert detect_cycle(None) is False                 # empty
    assert detect_cycle(build([1])) is False           # single node, no self-loop

    looped = build([1, 2, 3])
    looped.next.next.next = looped.next                # 3 -> 2
    assert detect_cycle(looped) is True

    self_loop = build([1])
    self_loop.next = self_loop                         # 1 -> 1
    assert detect_cycle(self_loop) is True

    print("Cycle Detection (Floyd's): all asserts passed")
