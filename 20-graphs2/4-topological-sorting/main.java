// Topological Sort — see main.py for the full explanation and the
// PATTERN this teaches (DFS finish order reversed orders a DAG by dependency).

import java.util.*;

class TopologicalSorting {

    static List<Integer> topologicalSort(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(e[1]);

        boolean[] visited = new boolean[V];
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < V; i++) {
            if (!visited[i]) dfs(i, adj, visited, stack);
        }
        List<Integer> order = new ArrayList<>();
        while (!stack.isEmpty()) order.add(stack.pop()); // reverse finish order
        return order;
    }

    private static void dfs(int node, List<List<Integer>> adj, boolean[] visited, Deque<Integer> stack) {
        visited[node] = true;
        for (int nxt : adj.get(node)) {
            if (!visited[nxt]) dfs(nxt, adj, visited, stack);
        }
        stack.push(node); // emitted after all descendants
    }

    static boolean isValidTopoOrder(List<Integer> order, int V, int[][] edges) {
        Set<Integer> distinct = new HashSet<>(order);
        if (order.size() != V || distinct.size() != V) return false;
        int[] pos = new int[V];
        for (int i = 0; i < V; i++) pos[order.get(i)] = i;
        for (int[] e : edges) if (pos[e[0]] >= pos[e[1]]) return false;
        return true;
    }

    public static void main(String[] args) {
        int[][] edges = {{2, 3}, {3, 1}, {4, 0}, {4, 1}, {5, 0}, {5, 2}};
        assert isValidTopoOrder(topologicalSort(6, edges), 6, edges);

        assert topologicalSort(4, new int[][]{{0, 1}, {1, 2}, {2, 3}}).equals(Arrays.asList(0, 1, 2, 3));

        int[][] diamond = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
        assert isValidTopoOrder(topologicalSort(4, diamond), 4, diamond);

        assert topologicalSort(1, new int[][]{}).equals(Arrays.asList(0));
        System.out.println("Topological Sort: all asserts passed");
    }
}
