// Binary Search on Index — see main.py for the full explanation and the
// PATTERN this teaches (halve a sorted search space each step).

#include <iostream>
#include <vector>
#include <cassert>

int binary_search(const std::vector<int>& nums, int target) {
    int low = 0, high = static_cast<int>(nums.size()) - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2; // avoids int overflow
        if (nums[mid] == target) {
            return mid;
        } else if (nums[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return -1;
}

int main() {
    assert(binary_search({1, 2, 3, 4, 5, 6, 7}, 4) == 3); // middle-ish
    assert(binary_search({1, 2, 3, 4, 5}, 1) == 0);       // first
    assert(binary_search({1, 2, 3, 4, 5}, 5) == 4);       // last
    assert(binary_search({1, 2, 3}, 9) == -1);            // above range
    assert(binary_search({1, 2, 3}, 0) == -1);            // below range
    assert(binary_search(std::vector<int>{}, 1) == -1);   // empty
    assert(binary_search({42}, 42) == 0);                 // single hit
    assert(binary_search({42}, 7) == -1);                 // single miss
    std::cout << "Binary Search on Index: all asserts passed" << std::endl;
    return 0;
}
