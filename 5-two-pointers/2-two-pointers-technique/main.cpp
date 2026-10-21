// Two Pointers (opposite ends) — see main.py for the full explanation and the
// PATTERN this teaches (move two pointers inward on a sorted array).

#include <iostream>
#include <vector>
#include <utility>
#include <cassert>

// Returns {i, j} summing to target (i < j), or {-1, -1} if no such pair exists.
std::pair<int, int> two_sum_sorted(const std::vector<int>& nums, int target) {
    int lo = 0, hi = static_cast<int>(nums.size()) - 1;
    while (lo < hi) {
        int s = nums[lo] + nums[hi];
        if (s == target) {
            return {lo, hi};
        } else if (s < target) {
            lo++; // sum too small: drop the smallest value still in play
        } else {
            hi--; // sum too big: drop the largest value still in play
        }
    }
    return {-1, -1};
}

int main() {
    assert((two_sum_sorted({1, 2, 4, 7, 11}, 9) == std::make_pair(1, 3)));  // 2 + 7
    assert((two_sum_sorted({2, 3, 4}, 6) == std::make_pair(0, 2)));         // 2 + 4
    assert((two_sum_sorted({1, 2, 3}, 7) == std::make_pair(-1, -1)));       // no pair
    assert((two_sum_sorted({1, 2}, 3) == std::make_pair(0, 1)));            // smallest array
    assert((two_sum_sorted({5}, 5) == std::make_pair(-1, -1)));             // single element
    assert((two_sum_sorted(std::vector<int>{}, 0) == std::make_pair(-1, -1))); // empty
    assert((two_sum_sorted({-3, -1, 2, 4}, 1) == std::make_pair(0, 3)));    // -3 + 4 = 1
    assert((two_sum_sorted({1, 2, 3, 4, 6}, 10) == std::make_pair(3, 4)));  // far ends
    std::cout << "Two Pointers (opposite ends): all asserts passed" << std::endl;
    return 0;
}
