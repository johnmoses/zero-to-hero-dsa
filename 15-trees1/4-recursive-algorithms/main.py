"""
Recursive Tree Algorithms — rebuild-it-cold walkthrough.

PATTERN:     "solve for a node = combine the answers for its children." Almost every
             tree quantity follows one recursive shape: base case on None, recurse on
             left and right, combine.
WHEN TO USE: height/depth, node/leaf counts, sums, "is balanced", diameter, min/max —
             any value defined in terms of subtrees. Signal: the answer for a tree is
             a simple function of the answers for its two subtrees.

THE SHAPE
  def f(node):
      if node is None: return <identity>
      return combine(f(node.left), f(node.right), node)

EXAMPLES: height (1 + max of children's heights), size (1 + sum of children's sizes),
  max value (max of node and children's maxes). Same skeleton, different combine.
"""


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def size(node):
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def tree_max(node):
    if node is None:
        return float("-inf")        # identity for max
    return max(node.data, tree_max(node.left), tree_max(node.right))


if __name__ == "__main__":
    #        1
    #       / \
    #      2   3
    #     /
    #    4
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)

    assert height(root) == 3
    assert size(root) == 4
    assert tree_max(root) == 4

    assert height(None) == 0          # empty tree
    assert size(TreeNode(9)) == 1     # single node
    assert tree_max(TreeNode(9)) == 9
    assert height(TreeNode(9)) == 1
    print("Recursive Tree Algorithms: all asserts passed")
