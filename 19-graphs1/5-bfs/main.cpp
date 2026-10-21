// Breadth-First Search (BFS) — see main.py for the full explanation and the
// PATTERN this teaches (rings of distance via a FIFO queue; shortest paths unweighted).

#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <queue>
#include <cassert>

using Graph = std::map<std::string, std::vector<std::string>>;

std::map<std::string, int> bfs_distances(const Graph& graph, const std::string& start) {
    std::map<std::string, int> dist;
    dist[start] = 0;
    std::queue<std::string> q;
    q.push(start);
    while (!q.empty()) {
        std::string node = q.front(); q.pop(); // FIFO
        auto it = graph.find(node);
        if (it != graph.end()) {
            for (const auto& neighbor : it->second) {
                if (!dist.count(neighbor)) {
                    dist[neighbor] = dist[node] + 1;
                    q.push(neighbor);
                }
            }
        }
    }
    return dist;
}

int main() {
    Graph g = {{"A", {"B", "C"}}, {"B", {"D"}}, {"C", {"D"}}, {"D", {}}};
    assert((bfs_distances(g, "A") == std::map<std::string, int>{{"A", 0}, {"B", 1}, {"C", 1}, {"D", 2}}));
    assert((bfs_distances({{"A", {}}}, "A") == std::map<std::string, int>{{"A", 0}}));
    assert((bfs_distances({{"A", {"B"}}, {"B", {"A"}}}, "A")
            == std::map<std::string, int>{{"A", 0}, {"B", 1}}));
    std::cout << "Breadth-First Search (BFS): all asserts passed" << std::endl;
    return 0;
}
