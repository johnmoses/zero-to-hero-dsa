// Search in Rotated Sorted Array — see main.py for the full explanation and the
// PATTERN this teaches (one half is always sorted; search that half's range).

#include <iostream>
#include <vector>
#include <cassert>

int search_rotated(const std::vector<int>& nums, int target) {
    int low = 0, high = static_cast<int>(nums.size()) - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (nums[mid] == target) {
            return mid;
        }
        if (nums[low] <= nums[mid]) {              // left half sorted
            if (nums[low] <= target && target < nums[mid]) {
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        } else {                                   // right half sorted
            if (nums[mid] < target && target <= nums[high]) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
    }
    return -1;
}

int main() {
    assert(search_rotated({4, 5, 6, 7, 0, 1, 2}, 0) == 4);  // rotated tail
    assert(search_rotated({4, 5, 6, 7, 0, 1, 2}, 4) == 0);  // pivot start
    assert(search_rotated({4, 5, 6, 7, 0, 1, 2}, 2) == 6);  // last
    assert(search_rotated({4, 5, 6, 7, 0, 1, 2}, 3) == -1); // absent
    assert(search_rotated({1, 2, 3, 4, 5}, 4) == 3);        // not rotated
    assert(search_rotated(std::vector<int>{}, 1) == -1);    // empty
    assert(search_rotated({5}, 5) == 0);                    // single hit
    assert(search_rotated({5}, 1) == -1);                   // single miss
    std::cout << "Search in Rotated Sorted Array: all asserts passed" << std::endl;
    return 0;
}
