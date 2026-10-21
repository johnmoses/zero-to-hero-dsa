// Interval Algorithms (Merge Intervals) — see main.py for the full explanation and
// the PATTERN this teaches (sort by start, then merge into the most recent interval).

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

using Interval = std::pair<int, int>;

std::vector<Interval> merge_intervals(std::vector<Interval> intervals) {
    if (intervals.empty()) return {};
    std::sort(intervals.begin(), intervals.end());
    std::vector<Interval> merged{intervals[0]};
    for (std::size_t i = 1; i < intervals.size(); i++) {
        auto& last = merged.back();
        if (intervals[i].first <= last.second) {
            last.second = std::max(last.second, intervals[i].second); // overlap
        } else {
            merged.push_back(intervals[i]);                           // disjoint
        }
    }
    return merged;
}

int main() {
    assert((merge_intervals({{1, 3}, {2, 6}, {8, 10}, {15, 18}})
            == std::vector<Interval>{{1, 6}, {8, 10}, {15, 18}}));
    assert((merge_intervals({}) == std::vector<Interval>{}));
    assert((merge_intervals({{1, 4}}) == std::vector<Interval>{{1, 4}}));
    assert((merge_intervals({{1, 4}, {4, 5}}) == std::vector<Interval>{{1, 5}}));
    assert((merge_intervals({{1, 10}, {2, 3}, {4, 5}}) == std::vector<Interval>{{1, 10}}));
    assert((merge_intervals({{5, 6}, {1, 2}}) == std::vector<Interval>{{1, 2}, {5, 6}}));
    std::cout << "Interval Algorithms (Merge Intervals): all asserts passed" << std::endl;
    return 0;
}
