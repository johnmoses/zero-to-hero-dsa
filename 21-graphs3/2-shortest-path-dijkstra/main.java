// Dijkstra's Shortest Path — see main.py for the full explanation and the
// PATTERN this teaches (greedy expansion of the nearest frontier node via a min-heap).

import java.util.*;

class Dijkstra {

    // graph: node -> list of {neighbor, weight} pairs (int-indexed nodes).
    static int[] dijkstra(List<int[]>[] graph, int start) {
        int n = graph.length;
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[start] = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        heap.add(new int[]{0, start}); // {distance, node}
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int d = top[0], node = top[1];
            if (d > dist[node]) continue;          // stale entry
            for (int[] edge : graph[node]) {
                int neighbor = edge[0], nd = d + edge[1];
                if (nd < dist[neighbor]) {
                    dist[neighbor] = nd;           // relax
                    heap.add(new int[]{nd, neighbor});
                }
            }
        }
        return dist;
    }

    @SuppressWarnings("unchecked")
    static List<int[]>[] newGraph(int n) {
        List<int[]>[] g = new List[n];
        for (int i = 0; i < n; i++) g[i] = new ArrayList<>();
        return g;
    }

    public static void main(String[] args) {
        // Nodes A=0, B=1, C=2, D=3.
        List<int[]>[] g = newGraph(4);
        g[0].add(new int[]{1, 1}); g[0].add(new int[]{2, 4});
        g[1].add(new int[]{2, 2}); g[1].add(new int[]{3, 5});
        g[2].add(new int[]{3, 1});
        assert Arrays.equals(dijkstra(g, 0), new int[]{0, 1, 3, 4}); // A->B->C->D

        List<int[]>[] lone = newGraph(1);
        assert Arrays.equals(dijkstra(lone, 0), new int[]{0});

        // unreachable node 2 keeps MAX_VALUE
        List<int[]>[] u = newGraph(3);
        u[0].add(new int[]{1, 2});
        assert Arrays.equals(dijkstra(u, 0), new int[]{0, 2, Integer.MAX_VALUE});

        System.out.println("Dijkstra's Shortest Path: all asserts passed");
    }
}
