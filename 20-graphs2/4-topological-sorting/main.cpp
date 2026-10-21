// Topological Sort — see main.py for the full explanation and the
// PATTERN this teaches (DFS finish order reversed orders a DAG by dependency).

#include <iostream>
#include <vector>
#include <algorithm>
#include <cassert>

void dfs(int node, const std::vector<std::vector<int>>& adj,
         std::vector<bool>& visited, std::vector<int>& stack) {
    visited[node] = true;
    for (int nxt : adj[node]) {
        if (!visited[nxt]) dfs(nxt, adj, visited, stack);
    }
    stack.push_back(node); // emitted after all descendants
}

std::vector<int> topological_sort(int V, const std::vector<std::pair<int, int>>& edges) {
    std::vector<std::vector<int>> adj(V);
    for (auto& e : edges) adj[e.first].push_back(e.second);
    std::vector<bool> visited(V, false);
    std::vector<int> stack;
    for (int i = 0; i < V; i++) {
        if (!visited[i]) dfs(i, adj, visited, stack);
    }
    std::reverse(stack.begin(), stack.end()); // reverse finish order
    return stack;
}

bool is_valid_topo_order(const std::vector<int>& order, int V,
                         const std::vector<std::pair<int, int>>& edges) {
    std::vector<int> sorted_order = order;
    std::sort(sorted_order.begin(), sorted_order.end());
    for (int i = 0; i < V; i++) if (sorted_order[i] != i) return false;
    std::vector<int> pos(V);
    for (int i = 0; i < V; i++) pos[order[i]] = i;
    for (auto& e : edges) if (pos[e.first] >= pos[e.second]) return false;
    return true;
}

int main() {
    std::vector<std::pair<int, int>> edges = {{2, 3}, {3, 1}, {4, 0}, {4, 1}, {5, 0}, {5, 2}};
    assert(is_valid_topo_order(topological_sort(6, edges), 6, edges));

    assert((topological_sort(4, {{0, 1}, {1, 2}, {2, 3}}) == std::vector<int>{0, 1, 2, 3}));

    std::vector<std::pair<int, int>> diamond = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
    assert(is_valid_topo_order(topological_sort(4, diamond), 4, diamond));

    assert((topological_sort(1, {}) == std::vector<int>{0}));
    std::cout << "Topological Sort: all asserts passed" << std::endl;
    return 0;
}
