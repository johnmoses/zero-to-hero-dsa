// Recursive Tree Algorithms — see main.py for the full explanation and the
// PATTERN this teaches (solve for a node by combining answers for its children).

class TreeNode {
    int data;
    TreeNode left, right;
    TreeNode(int data) { this.data = data; }
}

class RecursiveAlgorithms {

    static int height(TreeNode node) {
        if (node == null) return 0;
        return 1 + Math.max(height(node.left), height(node.right));
    }

    static int size(TreeNode node) {
        if (node == null) return 0;
        return 1 + size(node.left) + size(node.right);
    }

    static int treeMax(TreeNode node) {
        if (node == null) return Integer.MIN_VALUE; // identity for max
        return Math.max(node.data, Math.max(treeMax(node.left), treeMax(node.right)));
    }

    public static void main(String[] args) {
        TreeNode root = new TreeNode(1);
        root.left = new TreeNode(2);
        root.right = new TreeNode(3);
        root.left.left = new TreeNode(4);

        assert height(root) == 3;
        assert size(root) == 4;
        assert treeMax(root) == 4;
        assert height(null) == 0;
        assert size(new TreeNode(9)) == 1;
        assert treeMax(new TreeNode(9)) == 9;
        System.out.println("Recursive Tree Algorithms: all asserts passed");
    }
}
