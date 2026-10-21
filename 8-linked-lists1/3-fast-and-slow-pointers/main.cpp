// Fast & Slow Pointers — see main.py for the full explanation and the
// PATTERN this teaches (two pointers at different speeds expose structure, O(1) space).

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

Node* find_middle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;        // +1
        fast = fast->next->next;  // +2
    }
    return slow;
}

bool has_cycle(Node* head) {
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
    assert(find_middle(build({1, 2, 3, 4, 5}))->data == 3); // odd
    assert(find_middle(build({1, 2, 3, 4}))->data == 3);    // even -> second
    assert(find_middle(build({1}))->data == 1);             // single
    assert(find_middle(build({1, 2}))->data == 2);          // two

    assert(!has_cycle(build({1, 2, 3})));                   // straight
    assert(!has_cycle(nullptr));                            // empty

    Node* looped = build({1, 2, 3, 4});
    looped->next->next->next->next = looped->next;          // 4 -> 2
    assert(has_cycle(looped));

    std::cout << "Fast & Slow Pointers: all asserts passed" << std::endl;
    return 0;
}
