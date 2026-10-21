// Monotonic Deque — see main.py for the full explanation and the
// PATTERN this teaches (a sorted deque; its front is the current window's max).

#include <iostream>
#include <vector>
#include <deque>
#include <cassert>

std::vector<int> max_sliding_window(const std::vector<int>& nums, int k) {
    std::deque<int> dq; // indices, values decreasing
    std::vector<int> result;
    for (int i = 0; i < static_cast<int>(nums.size()); i++) {
        while (!dq.empty() && nums[dq.back()] < nums[i]) {
            dq.pop_back();
        }
        dq.push_back(i);
        if (dq.front() == i - k) {
            dq.pop_front();
        }
        if (i >= k - 1) {
            result.push_back(nums[dq.front()]);
        }
    }
    return result;
}

int main() {
    assert((max_sliding_window({1, 3, -1, -3, 5, 3, 6, 7}, 3) == std::vector<int>{3, 3, 5, 5, 6, 7}));
    assert((max_sliding_window({1, 2, 3, 4}, 2) == std::vector<int>{2, 3, 4}));
    assert((max_sliding_window({4, 3, 2, 1}, 2) == std::vector<int>{4, 3, 2}));
    assert((max_sliding_window({5, 5, 5}, 2) == std::vector<int>{5, 5}));
    assert((max_sliding_window({7}, 1) == std::vector<int>{7}));
    assert((max_sliding_window({2, 1, 3}, 3) == std::vector<int>{3}));
    std::cout << "Monotonic Deque: all asserts passed" << std::endl;
    return 0;
}
