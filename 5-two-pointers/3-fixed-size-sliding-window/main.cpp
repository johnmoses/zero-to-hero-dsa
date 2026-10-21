// Fixed-Size Sliding Window — see main.py for the full explanation and the
// PATTERN this teaches (slide a width-k window, add-one/drop-one in O(1)).

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

int max_sum_subarray(const std::vector<int>& nums, int k) {
    int window_sum = 0;
    for (int i = 0; i < k; i++) {
        window_sum += nums[i]; // first window, computed once
    }
    int max_sum = window_sum;

    for (std::size_t i = k; i < nums.size(); i++) {
        // O(1) update: add the entering element, drop the leaving one.
        window_sum += nums[i] - nums[i - k];
        max_sum = std::max(max_sum, window_sum);
    }
    return max_sum;
}

int main() {
    assert(max_sum_subarray({2, 1, 5, 1, 3, 2}, 3) == 9);  // [5,1,3]
    assert(max_sum_subarray({1, 2, 3, 4}, 2) == 7);        // [3,4]
    assert(max_sum_subarray({5, 5, 5}, 3) == 15);          // k == len
    assert(max_sum_subarray({4, 2, 1, 7}, 1) == 7);        // k == 1
    assert(max_sum_subarray({-1, -2, -3, -4}, 2) == -3);   // all negative
    assert(max_sum_subarray({3, 1, 2, 1, 3}, 2) == 4);     // first max wins
    std::cout << "Fixed-Size Sliding Window: all asserts passed" << std::endl;
    return 0;
}
