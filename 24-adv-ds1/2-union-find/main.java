// Union-Find (Disjoint Set Union) — see main.py for the full explanation and the
// PATTERN this teaches (near-O(1) find/union with path compression + union by rank).

import java.util.HashSet;
import java.util.Set;

class UnionFind {
    private final int[] parent;
    private final int[] rank;

    UnionFind(int size) {
        parent = new int[size];
        rank = new int[size];
        for (int i = 0; i < size; i++) parent[i] = i;
    }

    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]); // path compression
        return parent[x];
    }

    boolean union(int x, int y) {
        int rootX = find(x), rootY = find(y);
        if (rootX == rootY) return false;
        if (rank[rootX] < rank[rootY]) { int t = rootX; rootX = rootY; rootY = t; }
        parent[rootY] = rootX;
        if (rank[rootX] == rank[rootY]) rank[rootX]++;
        return true;
    }

    boolean connected(int x, int y) {
        return find(x) == find(y);
    }

    public static void main(String[] args) {
        UnionFind uf = new UnionFind(5);
        uf.union(0, 1);
        uf.union(1, 2);
        assert uf.connected(0, 2);
        assert !uf.connected(3, 2);
        assert !uf.union(0, 2);
        assert uf.union(3, 4);
        assert uf.connected(3, 4);

        Set<Integer> roots = new HashSet<>();
        for (int i = 0; i < 5; i++) roots.add(uf.find(i));
        assert roots.size() == 2;
        System.out.println("Union-Find (DSU): all asserts passed");
    }
}
