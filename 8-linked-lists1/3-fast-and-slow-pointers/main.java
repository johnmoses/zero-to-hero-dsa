// Fast & Slow Pointers — see main.py for the full explanation and the
// PATTERN this teaches (two pointers at different speeds expose structure, O(1) space).

class Node {
    int data;
    Node next;
    Node(int data) { this.data = data; this.next = null; }
}

class FastSlowPointers {

    static Node build(int[] values) {
        Node head = null, tail = null;
        for (int v : values) {
            Node node = new Node(v);
            if (head == null) { head = tail = node; }
            else { tail.next = node; tail = node; }
        }
        return head;
    }

    static Node findMiddle(Node head) {
        Node slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;       // +1
            fast = fast.next.next;  // +2
        }
        return slow;
    }

    static boolean hasCycle(Node head) {
        Node slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        assert findMiddle(build(new int[]{1, 2, 3, 4, 5})).data == 3; // odd
        assert findMiddle(build(new int[]{1, 2, 3, 4})).data == 3;    // even -> second
        assert findMiddle(build(new int[]{1})).data == 1;             // single
        assert findMiddle(build(new int[]{1, 2})).data == 2;          // two

        assert !hasCycle(build(new int[]{1, 2, 3}));                  // straight
        assert !hasCycle(null);                                       // empty

        Node looped = build(new int[]{1, 2, 3, 4});
        looped.next.next.next.next = looped.next;                     // 4 -> 2
        assert hasCycle(looped);

        System.out.println("Fast & Slow Pointers: all asserts passed");
    }
}
