// Strongly Connected Components (Kosaraju's) — see main.py for the full explanation
// and the PATTERN this teaches (DFS finish order, then DFS the reversed graph).

import java.util.*;

class StronglyConnectedComponents {

    static void dfs(Map<Integer, List<Integer>> g, int v, Set<Integer> seen, List<Integer> out) {
        seen.add(v);
        for (int nbr : g.getOrDefault(v, Collections.emptyList())) {
            if (!seen.contains(nbr)) dfs(g, nbr, seen, out);
        }
        out.add(v);
    }

    static List<List<Integer>> kosaraju(Map<Integer, List<Integer>> graph) {
        Set<Integer> seen = new HashSet<>();
        List<Integer> order = new ArrayList<>();
        for (int v : graph.keySet()) if (!seen.contains(v)) dfs(graph, v, seen, order);

        Map<Integer, List<Integer>> rev = new HashMap<>();
        for (int v : graph.keySet()) rev.put(v, new ArrayList<>());
        for (int u : graph.keySet())
            for (int v : graph.get(u)) rev.get(v).add(u);

        seen.clear();
        List<List<Integer>> sccs = new ArrayList<>();
        for (int i = order.size() - 1; i >= 0; i--) {
            int v = order.get(i);
            if (!seen.contains(v)) {
                List<Integer> comp = new ArrayList<>();
                dfs(rev, v, seen, comp);
                sccs.add(comp);
            }
        }
        return sccs;
    }

    static List<List<Integer>> normalize(List<List<Integer>> sccs) {
        List<List<Integer>> out = new ArrayList<>();
        for (List<Integer> c : sccs) { Collections.sort(c); out.add(c); }
        out.sort(Comparator.comparingInt(a -> a.get(0)));
        return out;
    }

    public static void main(String[] args) {
        Map<Integer, List<Integer>> graph = new HashMap<>();
        graph.put(0, List.of(1)); graph.put(1, List.of(2));
        graph.put(2, Arrays.asList(0, 3)); graph.put(3, List.of(4)); graph.put(4, List.of());
        assert normalize(kosaraju(graph)).equals(List.of(List.of(0, 1, 2), List.of(3), List.of(4)));

        Map<Integer, List<Integer>> cycle = new HashMap<>();
        cycle.put(0, List.of(1)); cycle.put(1, List.of(2)); cycle.put(2, List.of(0));
        assert normalize(kosaraju(cycle)).equals(List.of(List.of(0, 1, 2)));

        System.out.println("Strongly Connected Components (Kosaraju's): all asserts passed");
    }
}
