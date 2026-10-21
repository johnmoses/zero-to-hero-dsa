// Depth-First Search (DFS) — see main.py for the full explanation and the
// PATTERN this teaches (dive deep before backtracking; a visited set stops cycles).

import java.util.*;

class DFSGraph {

    static List<String> dfs(Map<String, List<String>> graph, String start) {
        Set<String> visited = new HashSet<>();
        List<String> order = new ArrayList<>();
        walk(graph, start, visited, order);
        return order;
    }

    private static void walk(Map<String, List<String>> graph, String node,
                             Set<String> visited, List<String> order) {
        visited.add(node);
        order.add(node);
        for (String neighbor : graph.getOrDefault(node, Collections.emptyList())) {
            if (!visited.contains(neighbor)) {
                walk(graph, neighbor, visited, order);
            }
        }
    }

    public static void main(String[] args) {
        Map<String, List<String>> g = new HashMap<>();
        g.put("A", Arrays.asList("B", "C"));
        g.put("B", Arrays.asList("D"));
        g.put("C", Arrays.asList("D"));
        g.put("D", Collections.emptyList());
        assert dfs(g, "A").equals(Arrays.asList("A", "B", "D", "C"));

        assert dfs(Map.of("A", List.of()), "A").equals(List.of("A"));
        assert dfs(Map.of("A", List.of("A")), "A").equals(List.of("A"));
        assert dfs(Map.of("A", List.of("B"), "B", List.of("A")), "A").equals(Arrays.asList("A", "B"));

        System.out.println("Depth-First Search (DFS): all asserts passed");
    }
}
