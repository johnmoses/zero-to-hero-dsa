// Classic D&C (Quickselect — kth smallest) — see main.py for the full explanation
// and the PATTERN this teaches (partition, then recurse into only one half).

#include <iostream>
#include <vector>
#include <optional>
#include <cassert>

int partition(std::vector<int>& arr, int lo, int hi) {
    int pivot = arr[hi], i = lo;
    for (int j = lo; j < hi; j++) {
        if (arr[j] < pivot) std::swap(arr[i++], arr[j]);
    }
    std::swap(arr[i], arr[hi]);
    return i;
}

// Returns the kth smallest (1-based), or nullopt if k is out of range.
std::optional<int> quickselect(std::vector<int> arr, int k) {
    int target = k - 1, lo = 0, hi = (int) arr.size() - 1;
    if (target < 0 || target >= (int) arr.size()) return std::nullopt;
    while (lo <= hi) {
        int p = partition(arr, lo, hi);
        if (p == target) return arr[p];
        else if (p < target) lo = p + 1;
        else hi = p - 1;
    }
    return std::nullopt;
}

int main() {
    assert(quickselect({7, 10, 4, 3, 20, 15}, 3) == 7);
    assert(quickselect({7, 10, 4, 3, 20, 15}, 1) == 3);
    assert(quickselect({7, 10, 4, 3, 20, 15}, 6) == 20);
    assert(quickselect({5}, 1) == 5);
    assert(quickselect({3, 1, 2}, 2) == 2);
    assert(quickselect({4, 4, 4, 4}, 2) == 4);
    assert(!quickselect({1, 2, 3}, 5).has_value());
    std::cout << "Classic D&C (Quickselect): all asserts passed" << std::endl;
    return 0;
}
