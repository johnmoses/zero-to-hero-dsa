// Hashing for O(1) Lookup — see main.py for the full explanation and the
// PATTERN this teaches (remember what you've seen; ask about the complement).

#include <iostream>
#include <vector>
#include <unordered_map>
#include <utility>
#include <cassert>

// Returns {i, j} summing to target, or {-1, -1} if no such pair exists.
std::pair<int, int> two_sum(const std::vector<int>& nums, int target) {
    std::unordered_map<int, int> seen; // value -> index
    for (int i = 0; i < static_cast<int>(nums.size()); i++) {
        int complement = target - nums[i];
        // Ask about the partner BEFORE recording ourselves.
        auto it = seen.find(complement);
        if (it != seen.end()) {
            return {it->second, i};
        }
        seen[nums[i]] = i;
    }
    return {-1, -1};
}

int main() {
    assert((two_sum({2, 7, 11, 15}, 9) == std::make_pair(0, 1)));    // 2 + 7
    assert((two_sum({3, 2, 4}, 6) == std::make_pair(1, 2)));         // 2 + 4
    assert((two_sum({3, 3}, 6) == std::make_pair(0, 1)));            // two equal values
    assert((two_sum({1, 2, 3}, 7) == std::make_pair(-1, -1)));       // no pair
    assert((two_sum(std::vector<int>{}, 5) == std::make_pair(-1, -1))); // empty
    assert((two_sum({5}, 5) == std::make_pair(-1, -1)));             // single element
    assert((two_sum({-1, -2, -3, -4}, -6) == std::make_pair(1, 3))); // negatives
    assert((two_sum({0, 4, 3, 0}, 0) == std::make_pair(0, 3)));      // two zeros
    std::cout << "Hashing for O(1) Lookup: all asserts passed" << std::endl;
    return 0;
}
