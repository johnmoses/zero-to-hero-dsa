// Cycle Detection (Floyd's) — Fast & Slow Pointers application.
// Full PATTERN walkthrough: ../../8-linked-lists1/3-fast-and-slow-pointers (and main.py here).

class Node {
    int data;
    Node next;
    Node(int data) { this.data = data; this.next = null; }
}

class CycleDetection {

    static Node build(int[] values) {
        Node head = null, tail = null;
        for (int v : values) {
            Node node = new Node(v);
            if (head == null) { head = tail = node; }
            else { tail.next = node; tail = node; }
        }
        return head;
    }

    static boolean detectCycle(Node head) {
        Node slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        assert !detectCycle(build(new int[]{1, 2, 3})); // straight
        assert !detectCycle(null);                      // empty
        assert !detectCycle(build(new int[]{1}));       // single node

        Node looped = build(new int[]{1, 2, 3});
        looped.next.next.next = looped.next;            // 3 -> 2
        assert detectCycle(looped);

        Node selfLoop = build(new int[]{1});
        selfLoop.next = selfLoop;                       // 1 -> 1
        assert detectCycle(selfLoop);

        System.out.println("Cycle Detection (Floyd's): all asserts passed");
    }
}
