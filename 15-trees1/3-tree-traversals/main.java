// Tree Traversals — see main.py for the full explanation and the
// PATTERN this teaches (three DFS orders by when you record the node, plus BFS levels).

import java.util.*;

class TreeNode {
    int data;
    TreeNode left, right;
    TreeNode(int data) { this.data = data; }
}

class TreeTraversals {

    static void inorder(TreeNode node, List<Integer> out) {
        if (node == null) return;
        inorder(node.left, out);
        out.add(node.data);
        inorder(node.right, out);
    }

    static void preorder(TreeNode node, List<Integer> out) {
        if (node == null) return;
        out.add(node.data);
        preorder(node.left, out);
        preorder(node.right, out);
    }

    static void postorder(TreeNode node, List<Integer> out) {
        if (node == null) return;
        postorder(node.left, out);
        postorder(node.right, out);
        out.add(node.data);
    }

    static List<Integer> levelOrder(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        if (root == null) return out;
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            out.add(node.data);
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return out;
    }

    static List<Integer> inorder(TreeNode r) { List<Integer> o = new ArrayList<>(); inorder(r, o); return o; }
    static List<Integer> preorder(TreeNode r) { List<Integer> o = new ArrayList<>(); preorder(r, o); return o; }
    static List<Integer> postorder(TreeNode r) { List<Integer> o = new ArrayList<>(); postorder(r, o); return o; }

    public static void main(String[] args) {
        TreeNode root = new TreeNode(1);
        root.left = new TreeNode(2);
        root.right = new TreeNode(3);
        root.left.left = new TreeNode(4);
        root.left.right = new TreeNode(5);

        assert inorder(root).equals(List.of(4, 2, 5, 1, 3));
        assert preorder(root).equals(List.of(1, 2, 4, 5, 3));
        assert postorder(root).equals(List.of(4, 5, 2, 3, 1));
        assert levelOrder(root).equals(List.of(1, 2, 3, 4, 5));
        assert inorder((TreeNode) null).equals(List.of());
        assert preorder(new TreeNode(7)).equals(List.of(7));
        System.out.println("Tree Traversals: all asserts passed");
    }
}
