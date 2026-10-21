// Variable-Size Sliding Window — see main.py for the full explanation and the
// PATTERN this teaches (grow to become valid, shrink to stay minimal).

#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <cassert>

int min_subarray_len(int target, const std::vector<int>& nums) {
    int start = 0;
    int curr_sum = 0;
    int min_len = INT_MAX; // "no valid window found yet"

    for (std::size_t end = 0; end < nums.size(); end++) {
        curr_sum += nums[end]; // element entering on the right

        // Valid window: shrink from the left while it stays valid.
        while (curr_sum >= target) {
            min_len = std::min(min_len, static_cast<int>(end) - start + 1);
            curr_sum -= nums[start]; // element leaving on the left
            start++;
        }
    }
    return min_len == INT_MAX ? 0 : min_len;
}

int main() {
    assert(min_subarray_len(7, {2, 3, 1, 2, 4, 3}) == 2); // [4,3]
    assert(min_subarray_len(4, {1, 4, 4}) == 1);          // single element
    assert(min_subarray_len(11, {1, 1, 1}) == 0);         // never reaches
    assert(min_subarray_len(6, {10}) == 1);               // one big element
    assert(min_subarray_len(100, std::vector<int>{}) == 0); // empty
    assert(min_subarray_len(8, {1, 2, 3, 4, 5}) == 2);    // len 2
    assert(min_subarray_len(15, {1, 2, 3, 4, 5}) == 5);   // whole array
    std::cout << "Variable-Size Sliding Window: all asserts passed" << std::endl;
    return 0;
}
