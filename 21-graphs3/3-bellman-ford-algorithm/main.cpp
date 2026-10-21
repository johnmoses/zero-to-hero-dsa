// Bellman-Ford Shortest Path — see main.py for the full explanation and the
// PATTERN this teaches (relax all edges V-1 times; one more pass detects neg cycles).

#include <iostream>
#include <vector>
#include <array>
#include <climits>
#include <optional>
#include <cassert>

const long long INF = LLONG_MAX;

// Returns distances from src, or nullopt if a reachable negative cycle exists.
std::optional<std::vector<long long>> bellman_ford(
        int V, const std::vector<std::array<int, 3>>& edges, int src) {
    std::vector<long long> dist(V, INF);
    dist[src] = 0;
    for (int pass = 0; pass < V - 1; pass++) {
        for (const auto& e : edges) {
            if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) {
                dist[e[1]] = dist[e[0]] + e[2];
            }
        }
    }
    for (const auto& e : edges) {
        if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) return std::nullopt;
    }
    return dist;
}

int main() {
    std::vector<std::array<int, 3>> edges = {
        {0, 1, -1}, {0, 2, 4}, {1, 2, 3}, {1, 3, 2},
        {1, 4, 2}, {3, 2, 5}, {3, 1, 1}, {4, 3, -3}};
    assert((bellman_ford(5, edges, 0) == std::vector<long long>{0, -1, 2, -2, 1}));

    assert((bellman_ford(3, {{0, 1, 5}, {1, 2, 3}}, 0) == std::vector<long long>{0, 5, 8}));
    assert((bellman_ford(2, {}, 0) == std::vector<long long>{0, INF}));

    assert(!bellman_ford(2, {{0, 1, 1}, {1, 0, -2}}, 0).has_value());
    std::cout << "Bellman-Ford Shortest Path: all asserts passed" << std::endl;
    return 0;
}
