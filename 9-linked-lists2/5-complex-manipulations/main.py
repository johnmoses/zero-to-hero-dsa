"""
Complex Linked List Manipulations (Reverse a Doubly Linked List) — walkthrough.

PATTERN:     in-place pointer rewiring — reverse a list by swapping each node's links
             as you walk, using a handful of temp pointers and O(1) extra space.
WHEN TO USE: reverse a list, swap pairs, rotate, reorder — any "rearrange the links,
             don't rebuild the list" task. Signal: "reverse in place", "O(1) space",
             "re-link the nodes".

PROBLEM: reverse a doubly linked list and return the new head.
  1 <-> 2 <-> 3  ->  3 <-> 2 <-> 1

KEY IDEA: for a doubly linked list, reversing is just swapping each node's `prev` and
  `next`. Walk the list; at each node swap its two pointers, then step to what is NOW
  its prev (the old next). The last node you process becomes the new head. O(1) space.
"""


class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def build(values):
    """Build a doubly linked list; return its head."""
    head = prev = None
    for v in values:
        node = DNode(v)
        if head is None:
            head = node
        else:
            prev.next = node
            node.prev = prev
        prev = node
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.data)
        head = head.next
    return out


def reverse(head):
    current = head
    new_head = head
    while current:
        # swap this node's two pointers
        current.prev, current.next = current.next, current.prev
        new_head = current          # last node visited becomes the new head
        current = current.prev      # old next (now prev) is the next to process
    return new_head


if __name__ == "__main__":
    assert to_list(reverse(build([1, 2, 3]))) == [3, 2, 1]
    assert to_list(reverse(build([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse(build([42]))) == [42]      # single node
    assert to_list(reverse(build([]))) == []          # empty list

    # reversing twice restores the original order
    assert to_list(reverse(reverse(build([1, 2, 3])))) == [1, 2, 3]

    # prev links are correct after reversal: walk back from the tail
    head = reverse(build([1, 2, 3]))
    tail = head
    while tail.next:
        tail = tail.next
    back = []
    while tail:
        back.append(tail.data)
        tail = tail.prev
    assert back == [1, 2, 3]
    print("Complex Linked List Manipulations: all asserts passed")
