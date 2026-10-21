// Kadane's Maximum Subarray — see main.py for the full explanation and the
// PATTERN this teaches (Running-State DP: extend vs. restart).

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

int max_subarray_sum(const std::vector<int>& nums) {
    // Empty input: no subarray to sum. Return 0 by this repo's contract.
    if (nums.empty()) {
        return 0;
    }

    // Seed with nums[0], not 0, so all-negative inputs return the least-bad
    // single element instead of a spurious 0.
    int best_ending_here = nums[0]; // best sum of a run ending at the current index
    int best_so_far = nums[0];      // best sum seen anywhere so far (the answer)

    for (std::size_t i = 1; i < nums.size(); i++) {
        int x = nums[i];
        // The decision: extend the previous run, or restart fresh at x.
        best_ending_here = std::max(x, best_ending_here + x);
        best_so_far = std::max(best_so_far, best_ending_here);
    }

    return best_so_far;
}

int main() {
    assert(max_subarray_sum({-2, 1, -3, 4, -1, 2, 1, -5, 4}) == 6); // classic: [4,-1,2,1]
    assert(max_subarray_sum({1, 2, 3}) == 6);                        // all positive
    assert(max_subarray_sum({-3, -1, -2}) == -1);                    // all negative
    assert(max_subarray_sum({5}) == 5);                              // single element
    assert(max_subarray_sum({-5}) == -5);                            // single negative
    assert(max_subarray_sum({4, -1, 2, 1}) == 6);                    // winning run alone
    assert(max_subarray_sum({-1, -2, -3, 10}) == 10);                // restart wins
    assert(max_subarray_sum(std::vector<int>{}) == 0);               // empty -> 0
    std::cout << "Kadane's Maximum Subarray: all asserts passed" << std::endl;
    return 0;
}
