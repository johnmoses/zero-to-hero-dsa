"""
Tree Traversals — rebuild-it-cold walkthrough.

PATTERN:     the four canonical ways to visit every node of a binary tree. Three are
             DFS variants (choose WHEN you record the node relative to its children);
             the fourth is BFS by levels.
WHEN TO USE: almost every tree problem starts by choosing a traversal. Signal:
             "in-order gives sorted order for a BST", "level order / by levels" -> BFS,
             "process children before parent" -> post-order.

THE FOUR ORDERS (record the node...)
  preorder:  BEFORE its children     -> root, left, right   (copy/serialize a tree)
  inorder:   BETWEEN its children    -> left, root, right   (sorted output for a BST)
  postorder: AFTER its children      -> left, right, root   (delete/free, sum subtrees)
  level:     BFS, row by row         -> a queue

KEY IDEA: the three DFS orders differ only in where "visit this node" sits relative to
  the two recursive calls. Level order swaps recursion+stack for an explicit queue.
"""

from collections import deque


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def inorder(node):
    if not node:
        return []
    return inorder(node.left) + [node.data] + inorder(node.right)


def preorder(node):
    if not node:
        return []
    return [node.data] + preorder(node.left) + preorder(node.right)


def postorder(node):
    if not node:
        return []
    return postorder(node.left) + postorder(node.right) + [node.data]


def level_order(root):
    if not root:
        return []
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        out.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return out


if __name__ == "__main__":
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    assert inorder(root) == [4, 2, 5, 1, 3]
    assert preorder(root) == [1, 2, 4, 5, 3]
    assert postorder(root) == [4, 5, 2, 3, 1]
    assert level_order(root) == [1, 2, 3, 4, 5]

    assert inorder(None) == []                  # empty tree
    assert preorder(TreeNode(7)) == [7]         # single node
    print("Tree Traversals: all asserts passed")
