// Dijkstra's Shortest Path — see main.py for the full explanation and the
// PATTERN this teaches (greedy expansion of the nearest frontier node via a min-heap).

#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <queue>
#include <climits>
#include <cassert>

using Edge = std::pair<std::string, int>;        // (neighbor, weight)
using Graph = std::map<std::string, std::vector<Edge>>;

std::map<std::string, int> dijkstra(const Graph& graph, const std::string& start) {
    std::map<std::string, int> dist;
    for (auto& kv : graph) dist[kv.first] = INT_MAX;
    dist[start] = 0;

    using State = std::pair<int, std::string>; // (distance, node)
    std::priority_queue<State, std::vector<State>, std::greater<State>> heap;
    heap.push({0, start});

    while (!heap.empty()) {
        auto [d, node] = heap.top(); heap.pop();
        if (d > dist[node]) continue;            // stale entry
        for (auto& [neighbor, weight] : graph.at(node)) {
            int nd = d + weight;
            if (nd < dist[neighbor]) {
                dist[neighbor] = nd;             // relax
                heap.push({nd, neighbor});
            }
        }
    }
    return dist;
}

int main() {
    Graph g = {{"A", {{"B", 1}, {"C", 4}}}, {"B", {{"C", 2}, {"D", 5}}}, {"C", {{"D", 1}}}, {"D", {}}};
    assert((dijkstra(g, "A") == std::map<std::string, int>{{"A", 0}, {"B", 1}, {"C", 3}, {"D", 4}}));
    assert((dijkstra({{"A", {}}}, "A") == std::map<std::string, int>{{"A", 0}}));
    assert((dijkstra({{"A", {{"B", 2}}}, {"B", {}}, {"C", {}}}, "A")
            == std::map<std::string, int>{{"A", 0}, {"B", 2}, {"C", INT_MAX}}));
    std::cout << "Dijkstra's Shortest Path: all asserts passed" << std::endl;
    return 0;
}
