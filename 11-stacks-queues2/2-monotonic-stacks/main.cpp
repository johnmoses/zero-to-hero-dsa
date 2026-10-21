// Monotonic Stack — see main.py for the full explanation and the
// PATTERN this teaches (a sorted stack; a new element resolves waiting items).

#include <iostream>
#include <vector>
#include <cassert>

std::vector<int> next_greater_elements(const std::vector<int>& nums) {
    std::vector<int> result(nums.size(), -1);
    std::vector<int> stack; // indices, values decreasing
    for (int i = 0; i < static_cast<int>(nums.size()); i++) {
        while (!stack.empty() && nums[stack.back()] < nums[i]) {
            result[stack.back()] = nums[i];
            stack.pop_back();
        }
        stack.push_back(i);
    }
    return result;
}

int main() {
    assert((next_greater_elements({2, 1, 2, 4, 3}) == std::vector<int>{4, 2, 4, -1, -1}));
    assert((next_greater_elements({1, 2, 3, 4}) == std::vector<int>{2, 3, 4, -1}));
    assert((next_greater_elements({4, 3, 2, 1}) == std::vector<int>{-1, -1, -1, -1}));
    assert((next_greater_elements({5}) == std::vector<int>{-1}));
    assert((next_greater_elements(std::vector<int>{}) == std::vector<int>{}));
    assert((next_greater_elements({2, 2, 2}) == std::vector<int>{-1, -1, -1}));
    std::cout << "Monotonic Stack: all asserts passed" << std::endl;
    return 0;
}
