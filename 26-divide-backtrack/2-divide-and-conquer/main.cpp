// Divide & Conquer (Merge Sort) — see main.py for the full explanation and the
// PATTERN this teaches (split in half, solve each, merge the sorted halves).

#include <iostream>
#include <vector>
#include <cassert>

std::vector<int> merge(const std::vector<int>& left, const std::vector<int>& right) {
    std::vector<int> merged;
    std::size_t i = 0, j = 0;
    while (i < left.size() && j < right.size()) {
        if (left[i] <= right[j]) merged.push_back(left[i++]); // <= keeps stable
        else merged.push_back(right[j++]);
    }
    while (i < left.size()) merged.push_back(left[i++]);
    while (j < right.size()) merged.push_back(right[j++]);
    return merged;
}

std::vector<int> merge_sort(const std::vector<int>& arr) {
    if (arr.size() <= 1) return arr;
    std::size_t mid = arr.size() / 2;
    std::vector<int> left(arr.begin(), arr.begin() + mid);
    std::vector<int> right(arr.begin() + mid, arr.end());
    return merge(merge_sort(left), merge_sort(right));
}

int main() {
    assert((merge_sort({38, 27, 43, 3, 9, 82, 10}) == std::vector<int>{3, 9, 10, 27, 38, 43, 82}));
    assert((merge_sort({}) == std::vector<int>{}));
    assert((merge_sort({1}) == std::vector<int>{1}));
    assert((merge_sort({2, 1}) == std::vector<int>{1, 2}));
    assert((merge_sort({5, 5, 5}) == std::vector<int>{5, 5, 5}));
    assert((merge_sort({3, 2, 1}) == std::vector<int>{1, 2, 3}));
    assert((merge_sort({-1, 4, -3, 0}) == std::vector<int>{-3, -1, 0, 4}));
    std::cout << "Divide & Conquer (Merge Sort): all asserts passed" << std::endl;
    return 0;
}
