// Minimum Spanning Tree (Prim's) — see main.py for the full explanation and the
// PATTERN this teaches (greedily pull the cheapest edge reaching a new vertex).

import java.util.*;

class MinimumSpanningTrees {

    static int primMstWeight(Map<Integer, List<int[]>> graph) {
        int start = graph.keySet().iterator().next();
        Set<Integer> inTree = new HashSet<>();
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        heap.add(new int[]{0, start}); // {weight, vertex}
        int total = 0;
        while (!heap.isEmpty() && inTree.size() < graph.size()) {
            int[] top = heap.poll();
            int weight = top[0], vertex = top[1];
            if (inTree.contains(vertex)) continue;
            inTree.add(vertex);
            total += weight;
            for (int[] edge : graph.get(vertex)) {
                if (!inTree.contains(edge[0])) heap.add(new int[]{edge[1], edge[0]});
            }
        }
        return total;
    }

    public static void main(String[] args) {
        Map<Integer, List<int[]>> graph = new HashMap<>();
        graph.put(0, Arrays.asList(new int[]{1, 2}, new int[]{3, 6}));
        graph.put(1, Arrays.asList(new int[]{0, 2}, new int[]{2, 3}, new int[]{3, 8}, new int[]{4, 5}));
        graph.put(2, Arrays.asList(new int[]{1, 3}, new int[]{4, 7}));
        graph.put(3, Arrays.asList(new int[]{0, 6}, new int[]{1, 8}));
        graph.put(4, Arrays.asList(new int[]{1, 5}, new int[]{2, 7}));
        assert primMstWeight(graph) == 16;

        Map<Integer, List<int[]>> single = new HashMap<>();
        single.put(0, Collections.emptyList());
        assert primMstWeight(single) == 0;

        Map<Integer, List<int[]>> tri = new HashMap<>();
        tri.put(0, Arrays.asList(new int[]{1, 1}, new int[]{2, 3}));
        tri.put(1, Arrays.asList(new int[]{0, 1}, new int[]{2, 2}));
        tri.put(2, Arrays.asList(new int[]{0, 3}, new int[]{1, 2}));
        assert primMstWeight(tri) == 3;

        System.out.println("Minimum Spanning Tree (Prim's): all asserts passed");
    }
}
