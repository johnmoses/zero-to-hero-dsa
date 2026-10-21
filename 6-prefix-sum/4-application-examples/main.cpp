// Prefix Sum Applications (Subarray Sum Equals K) — see main.py for the full
// explanation and the PATTERN this teaches (prefix sums + a hash map of counts).

#include <iostream>
#include <vector>
#include <unordered_map>
#include <cassert>

int subarray_sum(const std::vector<int>& nums, int k) {
    std::unordered_map<int, int> seen;
    seen[0] = 1; // empty prefix
    int running = 0, count = 0;
    for (int num : nums) {
        running += num;
        auto it = seen.find(running - k);
        if (it != seen.end()) count += it->second;
        seen[running]++;
    }
    return count;
}

int main() {
    assert(subarray_sum({1, 1, 1}, 2) == 2);
    assert(subarray_sum({1, 2, 3}, 3) == 2);
    assert(subarray_sum({1, 2, 3}, 7) == 0);
    assert(subarray_sum(std::vector<int>{}, 0) == 0);
    assert(subarray_sum({3, 4, 7, 2, -3, 1, 4, 2}, 7) == 4);
    assert(subarray_sum({0, 0, 0}, 0) == 6);
    std::cout << "Prefix Sum Applications: all asserts passed" << std::endl;
    return 0;
}
