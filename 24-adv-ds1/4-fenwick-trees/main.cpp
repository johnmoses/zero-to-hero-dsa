// Fenwick Tree / Binary Indexed Tree — see main.py for the full explanation and the
// PATTERN this teaches (lowest-set-bit jumps give O(log n) update and prefix sum).

#include <iostream>
#include <vector>
#include <cassert>

class FenwickTree {
    int size;
    std::vector<long long> tree;
public:
    explicit FenwickTree(int size) : size(size), tree(size + 1, 0) {} // 1-indexed

    void update(int idx, int delta) {
        while (idx <= size) {
            tree[idx] += delta;
            idx += idx & (-idx); // next block covering idx
        }
    }

    long long prefix_sum(int idx) const {
        long long result = 0;
        while (idx > 0) {
            result += tree[idx];
            idx -= idx & (-idx); // previous disjoint block
        }
        return result;
    }

    long long range_sum(int left, int right) const {
        return prefix_sum(right) - prefix_sum(left - 1);
    }
};

FenwickTree build(const std::vector<int>& data) {
    FenwickTree ft((int) data.size());
    for (int i = 0; i < (int) data.size(); i++) ft.update(i + 1, data[i]);
    return ft;
}

int main() {
    FenwickTree ft = build({1, 3, 5, 7, 9, 11});
    assert(ft.prefix_sum(3) == 9);
    assert(ft.prefix_sum(6) == 36);
    assert(ft.range_sum(2, 4) == 15);
    ft.update(3, 2);
    assert(ft.prefix_sum(3) == 11);
    assert(ft.range_sum(3, 3) == 7);
    assert(ft.prefix_sum(0) == 0);
    std::cout << "Fenwick Tree (BIT): all asserts passed" << std::endl;
    return 0;
}
