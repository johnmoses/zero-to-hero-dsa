// Strongly Connected Components (Kosaraju's) — see main.py for the full explanation
// and the PATTERN this teaches (DFS finish order, then DFS the reversed graph).

#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <cassert>

using Graph = std::map<int, std::vector<int>>;

void dfs(const Graph& g, int v, std::set<int>& seen, std::vector<int>& out) {
    seen.insert(v);
    auto it = g.find(v);
    if (it != g.end())
        for (int nbr : it->second)
            if (!seen.count(nbr)) dfs(g, nbr, seen, out);
    out.push_back(v);
}

std::vector<std::vector<int>> kosaraju(const Graph& graph) {
    std::set<int> seen;
    std::vector<int> order;
    for (auto& kv : graph) if (!seen.count(kv.first)) dfs(graph, kv.first, seen, order);

    Graph rev;
    for (auto& kv : graph) rev[kv.first];
    for (auto& kv : graph)
        for (int v : kv.second) rev[v].push_back(kv.first);

    seen.clear();
    std::vector<std::vector<int>> sccs;
    for (auto it = order.rbegin(); it != order.rend(); ++it) {
        if (!seen.count(*it)) {
            std::vector<int> comp;
            dfs(rev, *it, seen, comp);
            sccs.push_back(comp);
        }
    }
    return sccs;
}

std::vector<std::vector<int>> normalize(std::vector<std::vector<int>> sccs) {
    for (auto& c : sccs) std::sort(c.begin(), c.end());
    std::sort(sccs.begin(), sccs.end());
    return sccs;
}

int main() {
    Graph graph = {{0, {1}}, {1, {2}}, {2, {0, 3}}, {3, {4}}, {4, {}}};
    assert((normalize(kosaraju(graph)) == std::vector<std::vector<int>>{{0, 1, 2}, {3}, {4}}));

    Graph cycle = {{0, {1}}, {1, {2}}, {2, {0}}};
    assert((normalize(kosaraju(cycle)) == std::vector<std::vector<int>>{{0, 1, 2}}));

    Graph none = {{0, {}}, {1, {}}, {2, {}}};
    assert((normalize(kosaraju(none)) == std::vector<std::vector<int>>{{0}, {1}, {2}}));
    std::cout << "Strongly Connected Components (Kosaraju's): all asserts passed" << std::endl;
    return 0;
}
