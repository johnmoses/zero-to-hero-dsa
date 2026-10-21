// Cycle Detection (Floyd's) — Fast & Slow Pointers application.
// Full PATTERN walkthrough: ../../8-linked-lists1/3-fast-and-slow-pointers (and main.py here).

#include <iostream>
#include <vector>
#include <cassert>

struct Node {
    int data;
    Node* next;
    Node(int d) : data(d), next(nullptr) {}
};

Node* build(const std::vector<int>& values) {
    Node* head = nullptr;
    Node* tail = nullptr;
    for (int v : values) {
        Node* node = new Node(v);
        if (!head) { head = tail = node; }
        else { tail->next = node; tail = node; }
    }
    return head;
}

bool detect_cycle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}

int main() {
    assert(!detect_cycle(build({1, 2, 3}))); // straight
    assert(!detect_cycle(nullptr));          // empty
    assert(!detect_cycle(build({1})));       // single node

    Node* looped = build({1, 2, 3});
    looped->next->next->next = looped->next; // 3 -> 2
    assert(detect_cycle(looped));

    Node* self_loop = build({1});
    self_loop->next = self_loop;             // 1 -> 1
    assert(detect_cycle(self_loop));

    std::cout << "Cycle Detection (Floyd's): all asserts passed" << std::endl;
    return 0;
}
