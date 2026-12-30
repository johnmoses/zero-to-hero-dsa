"""
Tree Serialization — rebuild-it-cold walkthrough.

SCENARIO:    A decision tree must be saved to disk and loaded back exactly. Saving only the
             values in sorted order loses the shape: many different trees give the same list.
             Writing a preorder walk with an explicit marker for missing children keeps the
             shape, so every tree has its own string and loads back identically.
PATTERN:     encode a tree to a string and decode it back, using preorder DFS with an
             explicit marker for null children. The null markers are what make the
             encoding unambiguous.
WHEN TO USE: persist/transmit a tree, cache a structure, "serialize and deserialize a
             binary tree". Signal: turn a tree into a flat string and recover it exactly.

PROBLEM: serialize(root) -> string, deserialize(string) -> tree, such that
  deserialize(serialize(t)) rebuilds t.
  tree 1(2, 3(4,5)) -> "1,2,#,#,3,4,#,#,5,#,#,"

KEY IDEA: preorder writes node, then left subtree, then right subtree; a None becomes
  a sentinel "#". On the way back, consume the tokens in the SAME preorder: read a
  value (or #), build the node, then recursively build its left and right. Because
  every null is recorded, the shape is fully determined — no sibling ambiguity.
"""


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def serialize(root):
    def go(node):
        if node is None:
            return "#,"
        return f"{node.val}," + go(node.left) + go(node.right)
    return go(root)


def deserialize(data):
    tokens = iter(data.split(","))

    def go():
        val = next(tokens)
        if val == "#":
            return None
        node = TreeNode(int(val))
        node.left = go()      # preorder: left subtree consumed before right
        node.right = go()
        return node

    return go()


def _inorder(node):
    if node is None:
        return []
    return _inorder(node.left) + [node.val] + _inorder(node.right)


def scenario_demo():
    """Real-world scenario: save every possible 8-node tree and load it back."""
    def all_shapes(lo, hi):
        if lo > hi:
            return [None]
        trees = []
        for r in range(lo, hi + 1):
            for left in all_shapes(lo, r - 1):
                for right in all_shapes(r + 1, hi):
                    node = TreeNode(r)
                    node.left, node.right = left, right
                    trees.append(node)
        return trees

    trees = all_shapes(1, 8)                                 # every binary tree shape with 8 nodes
    inorder_only = {tuple(_inorder(t)) for t in trees}       # obvious approach: save the sorted values
    saved = {serialize(t) for t in trees}                    # preorder with null markers
    assert len(inorder_only) == 1                            # one string for every shape: ambiguous
    assert len(saved) == len(trees)                          # a distinct string for every shape
    assert all(serialize(deserialize(serialize(t))) == serialize(t) for t in trees)   # exact round trip
    print(f"measured: {len(trees):,} different trees | inorder-only saves {len(inorder_only)} distinct form | serialize saves {len(saved):,}")
    return {"trees": len(trees), "naive": len(trees), "pattern": 1, "distinct": len(saved)}


if __name__ == "__main__":
    #        1
    #       / \
    #      2   3
    #         / \
    #        4   5
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(5)

    assert serialize(root) == "1,2,#,#,3,4,#,#,5,#,#,"
    # round-trip preserves structure (compare by in-order)
    assert _inorder(deserialize(serialize(root))) == _inorder(root)

    assert serialize(None) == "#,"                 # empty tree
    assert deserialize(serialize(None)) is None
    single = TreeNode(7)
    assert _inorder(deserialize(serialize(single))) == [7]
    scenario_demo()
    print("Tree Serialization: all asserts passed")
