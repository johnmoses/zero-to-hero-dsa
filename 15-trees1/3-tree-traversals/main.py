"""
Tree Traversals — rebuild-it-cold walkthrough.

SCENARIO:    A file manager must delete a folder tree. A folder can only be deleted once it is
             empty. Visiting folders in the order you meet them (parent first) fails on every
             non-empty folder; visiting children before parents (postorder) never fails. The
             traversal order is the whole solution.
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


def scenario_demo():
    """Real-world scenario: delete a folder tree where only empty folders can be removed."""
    n = 1000
    nodes = [TreeNode(i) for i in range(n)]
    for i in range(n):                                       # a complete binary tree of folders
        if 2 * i + 1 < n:
            nodes[i].left = nodes[2 * i + 1]
        if 2 * i + 2 < n:
            nodes[i].right = nodes[2 * i + 2]
    root = nodes[0]

    def delete_all(order):
        remaining = set(order)
        failed = 0
        for folder in order:
            children = [c for c in (nodes[folder].left, nodes[folder].right) if c is not None]
            if any(c.data in remaining for c in children):   # folder is not empty yet
                failed += 1
            else:
                remaining.discard(folder)
        return failed, len(remaining)

    parent_first_failures, left_over = delete_all(preorder(root))   # obvious approach
    children_first_failures, left_over_post = delete_all(postorder(root))
    assert children_first_failures == 0 and left_over_post == 0
    assert parent_first_failures > 0
    print(f"measured: parent-first failed deletes = {parent_first_failures:,} of {n:,} | children-first = 0")
    return {"n": n, "naive": parent_first_failures, "pattern": 0}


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
    scenario_demo()
    print("Tree Traversals: all asserts passed")
