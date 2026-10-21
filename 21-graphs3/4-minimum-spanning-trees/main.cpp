// Minimum Spanning Tree (Prim's) — see main.py for the full explanation and the
// PATTERN this teaches (greedily pull the cheapest edge reaching a new vertex).

#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <queue>
#include <cassert>

using Edge = std::pair<int, int>;        // (neighbor, weight)
using Graph = std::map<int, std::vector<Edge>>;

int prim_mst_weight(const Graph& graph) {
    int start = graph.begin()->first;
    std::set<int> in_tree;
    using State = std::pair<int, int>;   // (weight, vertex)
    std::priority_queue<State, std::vector<State>, std::greater<State>> heap;
    heap.push({0, start});
    int total = 0;
    while (!heap.empty() && in_tree.size() < graph.size()) {
        auto [weight, vertex] = heap.top(); heap.pop();
        if (in_tree.count(vertex)) continue;
        in_tree.insert(vertex);
        total += weight;
        for (auto& [neighbor, w] : graph.at(vertex)) {
            if (!in_tree.count(neighbor)) heap.push({w, neighbor});
        }
    }
    return total;
}

int main() {
    Graph graph = {
        {0, {{1, 2}, {3, 6}}},
        {1, {{0, 2}, {2, 3}, {3, 8}, {4, 5}}},
        {2, {{1, 3}, {4, 7}}},
        {3, {{0, 6}, {1, 8}}},
        {4, {{1, 5}, {2, 7}}},
    };
    assert(prim_mst_weight(graph) == 16);
    assert(prim_mst_weight({{0, {}}}) == 0);
    assert(prim_mst_weight({{0, {{1, 1}, {2, 3}}}, {1, {{0, 1}, {2, 2}}}, {2, {{0, 3}, {1, 2}}}}) == 3);
    std::cout << "Minimum Spanning Tree (Prim's): all asserts passed" << std::endl;
    return 0;
}
