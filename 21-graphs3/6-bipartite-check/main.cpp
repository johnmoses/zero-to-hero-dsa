// Bipartite Check (2-coloring) — see main.py for the full explanation and the
// PATTERN this teaches (BFS 2-coloring; a same-colored edge means not bipartite).

#include <iostream>
#include <vector>
#include <map>
#include <queue>
#include <cassert>

using Graph = std::map<int, std::vector<int>>;

bool is_bipartite(const Graph& graph) {
    std::map<int, int> color;
    for (auto& kv : graph) {
        int start = kv.first;
        if (color.count(start)) continue;
        color[start] = 0;
        std::queue<int> q;
        q.push(start);
        while (!q.empty()) {
            int u = q.front(); q.pop();
            for (int v : graph.at(u)) {
                if (!color.count(v)) {
                    color[v] = 1 - color[u];
                    q.push(v);
                } else if (color[v] == color[u]) {
                    return false;
                }
            }
        }
    }
    return true;
}

int main() {
    assert(is_bipartite({{0, {1, 3}}, {1, {0, 2}}, {2, {1, 3}}, {3, {0, 2}}}));   // square
    assert(!is_bipartite({{0, {1, 2}}, {1, {0, 2}}, {2, {0, 1}}}));               // triangle
    assert(is_bipartite({{0, {}}, {1, {}}, {2, {}}}));                            // edgeless
    assert(is_bipartite({{0, {1}}, {1, {0}}}));                                   // single edge
    std::cout << "Bipartite Check (2-coloring): all asserts passed" << std::endl;
    return 0;
}
