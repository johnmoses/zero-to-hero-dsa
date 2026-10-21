// Complex Linked List Manipulations (Reverse a Doubly Linked List) — see main.py for
// the full explanation and the PATTERN this teaches (in-place pointer rewiring, O(1) space).

import java.util.ArrayList;
import java.util.List;

class DNode {
    int data;
    DNode prev, next;
    DNode(int data) { this.data = data; }
}

class ComplexManipulations {

    static DNode build(int[] values) {
        DNode head = null, prev = null;
        for (int v : values) {
            DNode node = new DNode(v);
            if (head == null) head = node;
            else { prev.next = node; node.prev = prev; }
            prev = node;
        }
        return head;
    }

    static List<Integer> toList(DNode head) {
        List<Integer> out = new ArrayList<>();
        for (DNode n = head; n != null; n = n.next) out.add(n.data);
        return out;
    }

    static DNode reverse(DNode head) {
        DNode current = head, newHead = head;
        while (current != null) {
            DNode tmp = current.prev;     // swap prev and next
            current.prev = current.next;
            current.next = tmp;
            newHead = current;            // last visited becomes new head
            current = current.prev;       // old next (now prev)
        }
        return newHead;
    }

    public static void main(String[] args) {
        assert toList(reverse(build(new int[]{1, 2, 3}))).equals(List.of(3, 2, 1));
        assert toList(reverse(build(new int[]{1, 2, 3, 4}))).equals(List.of(4, 3, 2, 1));
        assert toList(reverse(build(new int[]{42}))).equals(List.of(42));
        assert toList(reverse(build(new int[]{}))).equals(List.of());
        assert toList(reverse(reverse(build(new int[]{1, 2, 3})))).equals(List.of(1, 2, 3));
        System.out.println("Complex Linked List Manipulations: all asserts passed");
    }
}
