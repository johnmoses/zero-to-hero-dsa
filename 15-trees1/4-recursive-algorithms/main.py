"""
Recursive Tree Algorithms — rebuild-it-cold walkthrough.

SCENARIO:    A comment thread nests replies under replies. How deep is it, and which comment
             has the most upvotes? Walking from every comment up to the root repeats the same
             climbs; a recursive function asks each comment's children for their answer and
             combines them, visiting each comment once.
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


def scenario_demo():
    """Real-world scenario: measure the depth of a long comment thread."""
    import random
    rng = random.Random(13)
    depth = 400                                              # each reply has one nested reply and one leaf
    chain, leaves = [], []
    for level in range(depth):
        comment = TreeNode(rng.randint(0, 10_000))           # data = upvotes
        comment.parent = chain[-1] if chain else None
        if chain:
            chain[-1].left = comment
        chain.append(comment)
        leaf = TreeNode(rng.randint(0, 10_000))
        leaf.parent = comment
        comment.right = leaf
        leaves.append(leaf)
    root = chain[0]
    everyone = chain + leaves

    # Obvious approach: from every comment, climb to the top to measure its depth.
    climb_steps, deepest = 0, 0
    for comment in everyone:
        d, node = 1, comment
        while node.parent is not None:
            node = node.parent
            d += 1
            climb_steps += 1
        deepest = max(deepest, d)

    assert height(root) == deepest == depth + 1              # same answer
    assert size(root) == len(everyone)
    assert tree_max(root) == max(c.data for c in everyone)   # most upvotes
    visits = size(root)                                      # recursion visits each comment once
    assert climb_steps > 50 * visits
    print(f"measured: climbing steps = {climb_steps:,} | recursion visits = {visits:,}")
    return {"n": visits, "depth": depth, "naive": climb_steps, "pattern": visits}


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
    scenario_demo()
    print("Recursive Tree Algorithms: all asserts passed")
