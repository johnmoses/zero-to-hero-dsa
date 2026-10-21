// Monotonic Stack Applications (Daily Temperatures) — Monotonic Stack pattern.
// Full PATTERN walkthrough: ../../11-stacks-queues2/2-monotonic-stacks (and main.py here).

#include <iostream>
#include <vector>
#include <cassert>

std::vector<int> daily_temperatures(const std::vector<int>& temps) {
    std::vector<int> result(temps.size(), 0);
    std::vector<int> stack; // indices awaiting a warmer day
    for (int i = 0; i < static_cast<int>(temps.size()); i++) {
        while (!stack.empty() && temps[stack.back()] < temps[i]) {
            int prev = stack.back();
            stack.pop_back();
            result[prev] = i - prev; // distance to the warmer day
        }
        stack.push_back(i);
    }
    return result;
}

int main() {
    assert((daily_temperatures({73, 74, 75, 71, 69, 72, 76, 73}) == std::vector<int>{1, 1, 4, 2, 1, 1, 0, 0}));
    assert((daily_temperatures({30, 40, 50, 60}) == std::vector<int>{1, 1, 1, 0}));
    assert((daily_temperatures({60, 50, 40, 30}) == std::vector<int>{0, 0, 0, 0}));
    assert((daily_temperatures({50}) == std::vector<int>{0}));
    assert((daily_temperatures(std::vector<int>{}) == std::vector<int>{}));
    assert((daily_temperatures({40, 40, 40}) == std::vector<int>{0, 0, 0}));
    std::cout << "Monotonic Stack Applications: all asserts passed" << std::endl;
    return 0;
}
