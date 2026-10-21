// Depth-First Search (DFS) — see main.py for the full explanation and the
// PATTERN this teaches (dive deep before backtracking; a visited set stops cycles).

#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <set>
#include <cassert>

using Graph = std::map<std::string, std::vector<std::string>>;

void walk(const Graph& graph, const std::string& node,
          std::set<std::string>& visited, std::vector<std::string>& order) {
    visited.insert(node);
    order.push_back(node);
    auto it = graph.find(node);
    if (it != graph.end()) {
        for (const auto& neighbor : it->second) {
            if (!visited.count(neighbor)) {
                walk(graph, neighbor, visited, order);
            }
        }
    }
}

std::vector<std::string> dfs(const Graph& graph, const std::string& start) {
    std::set<std::string> visited;
    std::vector<std::string> order;
    walk(graph, start, visited, order);
    return order;
}

int main() {
    Graph g = {{"A", {"B", "C"}}, {"B", {"D"}}, {"C", {"D"}}, {"D", {}}};
    assert((dfs(g, "A") == std::vector<std::string>{"A", "B", "D", "C"}));
    assert((dfs({{"A", {}}}, "A") == std::vector<std::string>{"A"}));
    assert((dfs({{"A", {"A"}}}, "A") == std::vector<std::string>{"A"}));
    assert((dfs({{"A", {"B"}}, {"B", {"A"}}}, "A") == std::vector<std::string>{"A", "B"}));
    std::cout << "Depth-First Search (DFS): all asserts passed" << std::endl;
    return 0;
}
