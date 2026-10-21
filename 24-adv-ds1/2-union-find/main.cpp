// Union-Find (Disjoint Set Union) — see main.py for the full explanation and the
// PATTERN this teaches (near-O(1) find/union with path compression + union by rank).

#include <iostream>
#include <vector>
#include <numeric>
#include <set>
#include <cassert>

class UnionFind {
    std::vector<int> parent;
    std::vector<int> rank_;
public:
    explicit UnionFind(int size) : parent(size), rank_(size, 0) {
        std::iota(parent.begin(), parent.end(), 0); // each its own root
    }

    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]); // path compression
        return parent[x];
    }

    bool unite(int x, int y) {
        int root_x = find(x), root_y = find(y);
        if (root_x == root_y) return false;
        if (rank_[root_x] < rank_[root_y]) std::swap(root_x, root_y);
        parent[root_y] = root_x;
        if (rank_[root_x] == rank_[root_y]) rank_[root_x]++;
        return true;
    }

    bool connected(int x, int y) { return find(x) == find(y); }
};

int main() {
    UnionFind uf(5);
    uf.unite(0, 1);
    uf.unite(1, 2);
    assert(uf.connected(0, 2));
    assert(!uf.connected(3, 2));
    assert(!uf.unite(0, 2));
    assert(uf.unite(3, 4));
    assert(uf.connected(3, 4));

    std::set<int> roots;
    for (int i = 0; i < 5; i++) roots.insert(uf.find(i));
    assert(roots.size() == 2);
    std::cout << "Union-Find (DSU): all asserts passed" << std::endl;
    return 0;
}
