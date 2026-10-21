// Difference Arrays — see main.py for the full explanation and the
// PATTERN this teaches (mark range edits at boundaries; one prefix sum replays them).

#include <iostream>
#include <vector>
#include <array>
#include <cassert>

// ops: each is {l, r, val} meaning "add val to every index in [l, r]".
std::vector<int> range_updates(int n, const std::vector<std::array<int, 3>>& ops) {
    std::vector<int> diff(n + 1, 0);
    for (const auto& op : ops) {
        diff[op[0]] += op[2];       // increase begins at l
        diff[op[1] + 1] -= op[2];   // ...undone just past r
    }
    std::vector<int> result(n, 0);
    int running = 0;
    for (int i = 0; i < n; i++) {
        running += diff[i];
        result[i] = running;
    }
    return result;
}

int main() {
    assert((range_updates(5, {{1, 3, 5}}) == std::vector<int>{0, 5, 5, 5, 0}));
    assert((range_updates(5, {}) == std::vector<int>{0, 0, 0, 0, 0}));
    assert((range_updates(4, {{0, 3, 2}}) == std::vector<int>{2, 2, 2, 2}));
    assert((range_updates(5, {{0, 1, 1}, {3, 4, 2}}) == std::vector<int>{1, 1, 0, 2, 2}));
    assert((range_updates(5, {{0, 2, 1}, {1, 3, 1}}) == std::vector<int>{1, 2, 2, 1, 0}));
    assert((range_updates(3, {{1, 1, 7}}) == std::vector<int>{0, 7, 0}));
    std::cout << "Difference Arrays: all asserts passed" << std::endl;
    return 0;
}
