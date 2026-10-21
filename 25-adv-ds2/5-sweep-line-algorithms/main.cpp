// Sweep Line (Max Overlapping Intervals) — see main.py for the full explanation and
// the PATTERN this teaches (+1/-1 events, sort, sweep a running active count).

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

int max_overlaps(const std::vector<std::pair<int, int>>& intervals) {
    std::vector<std::pair<int, int>> events; // (position, +1 start / -1 end)
    for (auto& iv : intervals) {
        events.push_back({iv.first, 1});
        events.push_back({iv.second, -1});
    }
    // sort by position; at ties, -1 (end) before +1 (start)
    std::sort(events.begin(), events.end());

    int active = 0, best = 0;
    for (auto& [pos, delta] : events) {
        active += delta;
        best = std::max(best, active);
    }
    return best;
}

int main() {
    assert(max_overlaps({{1, 4}, {2, 5}, {3, 6}}) == 3);
    assert(max_overlaps({}) == 0);
    assert(max_overlaps({{1, 2}}) == 1);
    assert(max_overlaps({{1, 2}, {3, 4}}) == 1);
    assert(max_overlaps({{1, 2}, {2, 3}}) == 1);
    assert(max_overlaps({{1, 5}, {2, 3}, {4, 6}, {4, 5}}) == 3);
    std::cout << "Sweep Line (Max Overlaps): all asserts passed" << std::endl;
    return 0;
}
