// Complex Linked List Manipulations (Reverse a Doubly Linked List) — see main.py for
// the full explanation and the PATTERN this teaches (in-place pointer rewiring, O(1) space).

#include <iostream>
#include <vector>
#include <cassert>

struct DNode {
    int data;
    DNode* prev = nullptr;
    DNode* next = nullptr;
    DNode(int d) : data(d) {}
};

DNode* build(const std::vector<int>& values) {
    DNode* head = nullptr;
    DNode* prev = nullptr;
    for (int v : values) {
        DNode* node = new DNode(v);
        if (!head) head = node;
        else { prev->next = node; node->prev = prev; }
        prev = node;
    }
    return head;
}

std::vector<int> to_list(DNode* head) {
    std::vector<int> out;
    for (DNode* n = head; n; n = n->next) out.push_back(n->data);
    return out;
}

DNode* reverse(DNode* head) {
    DNode* current = head;
    DNode* new_head = head;
    while (current) {
        std::swap(current->prev, current->next); // swap the two pointers
        new_head = current;                       // last visited becomes new head
        current = current->prev;                  // old next (now prev)
    }
    return new_head;
}

int main() {
    assert((to_list(reverse(build({1, 2, 3}))) == std::vector<int>{3, 2, 1}));
    assert((to_list(reverse(build({1, 2, 3, 4}))) == std::vector<int>{4, 3, 2, 1}));
    assert((to_list(reverse(build({42}))) == std::vector<int>{42}));
    assert((to_list(reverse(build({}))) == std::vector<int>{}));
    assert((to_list(reverse(reverse(build({1, 2, 3})))) == std::vector<int>{1, 2, 3}));
    std::cout << "Complex Linked List Manipulations: all asserts passed" << std::endl;
    return 0;
}
