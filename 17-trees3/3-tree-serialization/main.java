// Tree Serialization — see main.py for the full explanation and the
// PATTERN this teaches (preorder DFS with null markers makes the encoding unambiguous).

import java.util.*;

class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) { this.val = val; }
}

class TreeSerialization {

    static String serialize(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        go(root, sb);
        return sb.toString();
    }

    private static void go(TreeNode node, StringBuilder sb) {
        if (node == null) { sb.append("#,"); return; }
        sb.append(node.val).append(",");
        go(node.left, sb);
        go(node.right, sb);
    }

    static TreeNode deserialize(String data) {
        Deque<String> tokens = new ArrayDeque<>(Arrays.asList(data.split(",")));
        return build(tokens);
    }

    private static TreeNode build(Deque<String> tokens) {
        String val = tokens.poll();
        if (val == null || val.equals("#")) return null;
        TreeNode node = new TreeNode(Integer.parseInt(val));
        node.left = build(tokens);
        node.right = build(tokens);
        return node;
    }

    static List<Integer> inorder(TreeNode node) {
        if (node == null) return new ArrayList<>();
        List<Integer> out = new ArrayList<>(inorder(node.left));
        out.add(node.val);
        out.addAll(inorder(node.right));
        return out;
    }

    public static void main(String[] args) {
        TreeNode root = new TreeNode(1);
        root.left = new TreeNode(2);
        root.right = new TreeNode(3);
        root.right.left = new TreeNode(4);
        root.right.right = new TreeNode(5);

        assert serialize(root).equals("1,2,#,#,3,4,#,#,5,#,#,");
        assert inorder(deserialize(serialize(root))).equals(inorder(root));
        assert serialize(null).equals("#,");
        assert deserialize(serialize(null)) == null;
        assert inorder(deserialize(serialize(new TreeNode(7)))).equals(List.of(7));
        System.out.println("Tree Serialization: all asserts passed");
    }
}
