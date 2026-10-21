// Binary Search on the Answer — see main.py for the full explanation and the
// PATTERN this teaches (binary-search the range of answers via a monotonic check).

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

long long hours_needed(const std::vector<int>& piles, int speed) {
    long long hours = 0;
    for (int p : piles) {
        hours += (p + speed - 1) / speed; // ceil(p / speed)
    }
    return hours;
}

int min_eating_speed(const std::vector<int>& piles, int h) {
    int lo = 1, hi = 0;
    for (int p : piles) hi = std::max(hi, p);
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (hours_needed(piles, mid) <= h) {
            hi = mid;      // feasible -> try slower
        } else {
            lo = mid + 1;  // too slow -> speed up
        }
    }
    return lo;
}

int main() {
    assert(min_eating_speed({3, 6, 7, 11}, 8) == 4);
    assert(min_eating_speed({30, 11, 23, 4, 20}, 5) == 30);
    assert(min_eating_speed({30, 11, 23, 4, 20}, 6) == 23);
    assert(min_eating_speed({1}, 1) == 1);
    assert(min_eating_speed({1000000000}, 2) == 500000000);
    assert(min_eating_speed({4, 4, 4}, 3) == 4);
    std::cout << "Binary Search on the Answer: all asserts passed" << std::endl;
    return 0;
}
