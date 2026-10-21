// Top-K Elements — see main.py for the full explanation and the
// PATTERN this teaches (a size-k min-heap keeps the best candidates; evict the root).

#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>
#include <cassert>

// Returns the k largest values of nums, sorted ascending.
std::vector<int> find_top_k_elements(const std::vector<int>& nums, int k) {
    if (k <= 0) return {};
    std::priority_queue<int, std::vector<int>, std::greater<int>> min_heap; // root = smallest kept
    for (int num : nums) {
        if (static_cast<int>(min_heap.size()) < k) {
            min_heap.push(num);
        } else if (num > min_heap.top()) { // beats the weakest kept value
            min_heap.pop();
            min_heap.push(num);
        }
    }
    std::vector<int> result;
    while (!min_heap.empty()) { result.push_back(min_heap.top()); min_heap.pop(); }
    std::sort(result.begin(), result.end()); // deterministic order
    return result;
}

int main() {
    assert((find_top_k_elements({3, 1, 4, 1, 5, 9, 2, 6, 5}, 3) == std::vector<int>{5, 6, 9}));
    assert((find_top_k_elements({1, 2, 3}, 1) == std::vector<int>{3}));
    assert((find_top_k_elements({5, 4, 3, 2, 1}, 5) == std::vector<int>{1, 2, 3, 4, 5}));
    assert((find_top_k_elements({4, 4, 4}, 2) == std::vector<int>{4, 4}));
    assert((find_top_k_elements({1, 2}, 0) == std::vector<int>{}));
    assert((find_top_k_elements({-5, -1, -3}, 2) == std::vector<int>{-3, -1}));
    std::cout << "Top-K Elements: all asserts passed" << std::endl;
    return 0;
}
