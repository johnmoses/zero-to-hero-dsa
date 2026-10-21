// Bellman-Ford Shortest Path — see main.py for the full explanation and the
// PATTERN this teaches (relax all edges V-1 times; one more pass detects neg cycles).

import java.util.Arrays;

class BellmanFord {

    // Returns distances from src, or null if a reachable negative cycle exists.
    static long[] bellmanFord(int V, int[][] edges, int src) {
        long INF = Long.MAX_VALUE;
        long[] dist = new long[V];
        Arrays.fill(dist, INF);
        dist[src] = 0;
        for (int pass = 0; pass < V - 1; pass++) {
            for (int[] e : edges) {
                if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) {
                    dist[e[1]] = dist[e[0]] + e[2];
                }
            }
        }
        for (int[] e : edges) {
            if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) return null;
        }
        return dist;
    }

    public static void main(String[] args) {
        int[][] edges = {{0, 1, -1}, {0, 2, 4}, {1, 2, 3}, {1, 3, 2},
                         {1, 4, 2}, {3, 2, 5}, {3, 1, 1}, {4, 3, -3}};
        assert Arrays.equals(bellmanFord(5, edges, 0), new long[]{0, -1, 2, -2, 1});

        assert Arrays.equals(bellmanFord(3, new int[][]{{0, 1, 5}, {1, 2, 3}}, 0), new long[]{0, 5, 8});
        assert Arrays.equals(bellmanFord(2, new int[][]{}, 0), new long[]{0, Long.MAX_VALUE});

        assert bellmanFord(2, new int[][]{{0, 1, 1}, {1, 0, -2}}, 0) == null;
        System.out.println("Bellman-Ford Shortest Path: all asserts passed");
    }
}
