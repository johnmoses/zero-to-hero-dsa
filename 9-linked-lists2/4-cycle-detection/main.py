"""
Cycle Detection (Floyd's) — rebuild-it-cold walkthrough.

SCENARIO:    A memory allocator keeps freed blocks in a linked list. A corrupted block points
             back to an earlier one. "Just walk the list" never ends, and a step cap cannot
             tell a loop from a very long list. Floyd's pointers reach a verdict within a few
             passes around the loop.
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


class _CountedNode:
    """A node that counts reads of `.next`, so the demo can measure steps."""
    reads = 0

    def __init__(self, data):
        self.data = data
        self._next = None

    @property
    def next(self):
        _CountedNode.reads += 1
        return self._next

    @next.setter
    def next(self, value):
        self._next = value


def scenario_demo():
    """Real-world scenario: a corrupted free-list that loops back on itself."""
    tail_len, loop_len = 500, 1000
    nodes = [_CountedNode(i) for i in range(tail_len + loop_len)]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    nodes[-1].next = nodes[tail_len]                         # corrupted: points back into the list

    # Obvious approach: walk until the end, giving up after a step cap.
    step_cap, node, steps = 1_000_000, nodes[0], 0
    while node is not None and steps < step_cap:
        node = node.next
        steps += 1
    assert node is not None and steps == step_cap            # burned the whole cap, still no verdict

    _CountedNode.reads = 0
    assert detect_cycle(nodes[0]) is True
    reads = _CountedNode.reads
    assert reads <= 4 * (tail_len + loop_len)
    print(f"measured: walk-with-cap steps = {step_cap:,} (no verdict) | Floyd's pointer reads = {reads:,}")
    return {"tail": tail_len, "loop": loop_len, "naive": step_cap, "pattern": reads}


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

    scenario_demo()
    print("Cycle Detection (Floyd's): all asserts passed")
