// Breadth-First Search (BFS) — see main.py for the full explanation and the
// PATTERN this teaches (rings of distance via a FIFO queue; shortest paths unweighted).

import java.util.*;

class BFSGraph {

    static Map<String, Integer> bfsDistances(Map<String, List<String>> graph, String start) {
        Map<String, Integer> dist = new HashMap<>();
        dist.put(start, 0);
        Deque<String> queue = new ArrayDeque<>();
        queue.add(start);
        while (!queue.isEmpty()) {
            String node = queue.poll(); // FIFO
            for (String neighbor : graph.getOrDefault(node, Collections.emptyList())) {
                if (!dist.containsKey(neighbor)) {
                    dist.put(neighbor, dist.get(node) + 1);
                    queue.add(neighbor);
                }
            }
        }
        return dist;
    }

    public static void main(String[] args) {
        Map<String, List<String>> g = new HashMap<>();
        g.put("A", Arrays.asList("B", "C"));
        g.put("B", Arrays.asList("D"));
        g.put("C", Arrays.asList("D"));
        g.put("D", Collections.emptyList());
        assert bfsDistances(g, "A").equals(Map.of("A", 0, "B", 1, "C", 1, "D", 2));

        assert bfsDistances(Map.of("A", List.of()), "A").equals(Map.of("A", 0));
        assert bfsDistances(Map.of("A", List.of("B"), "B", List.of("A")), "A")
                .equals(Map.of("A", 0, "B", 1));

        System.out.println("Breadth-First Search (BFS): all asserts passed");
    }
}
