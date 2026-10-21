// Bipartite Check (2-coloring) — see main.py for the full explanation and the
// PATTERN this teaches (BFS 2-coloring; a same-colored edge means not bipartite).

import java.util.*;

class BipartiteCheck {

    static boolean isBipartite(Map<Integer, List<Integer>> graph) {
        Map<Integer, Integer> color = new HashMap<>();
        for (int start : graph.keySet()) {
            if (color.containsKey(start)) continue;
            color.put(start, 0);
            Deque<Integer> queue = new ArrayDeque<>();
            queue.add(start);
            while (!queue.isEmpty()) {
                int u = queue.poll();
                for (int v : graph.get(u)) {
                    if (!color.containsKey(v)) {
                        color.put(v, 1 - color.get(u));
                        queue.add(v);
                    } else if (color.get(v).equals(color.get(u))) {
                        return false;
                    }
                }
            }
        }
        return true;
    }

    public static void main(String[] args) {
        Map<Integer, List<Integer>> square = new HashMap<>();
        square.put(0, List.of(1, 3)); square.put(1, List.of(0, 2));
        square.put(2, List.of(1, 3)); square.put(3, List.of(0, 2));
        assert isBipartite(square);

        Map<Integer, List<Integer>> triangle = new HashMap<>();
        triangle.put(0, List.of(1, 2)); triangle.put(1, List.of(0, 2)); triangle.put(2, List.of(0, 1));
        assert !isBipartite(triangle);

        Map<Integer, List<Integer>> edgeless = new HashMap<>();
        edgeless.put(0, List.of()); edgeless.put(1, List.of());
        assert isBipartite(edgeless);

        System.out.println("Bipartite Check (2-coloring): all asserts passed");
    }
}
