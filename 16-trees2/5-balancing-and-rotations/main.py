# Tree Rotations - Python Example

# Defines a basic node for a binary tree.
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Performs a left rotation on the subtree rooted at x.
# This is used when a node's right child is "heavy".
def left_rotate(x):
    # y becomes the new root of the subtree.
    y = x.right
    # y's left child becomes x's right child.
    x.right = y.left
    # x becomes y's left child.
    y.left = x
    # Return the new root of the subtree.
    return y

# Performs a right rotation on the subtree rooted at y.
# This is used when a node's left child is "heavy".
def right_rotate(y):
    # x becomes the new root of the subtree.
    x = y.left
    # x's right child becomes y's left child.
    y.left = x.right
    # y becomes x's right child.
    x.right = y
    # Return the new root of the subtree.
    return x

# Usage Example:
# Create a simple tree structure that is unbalanced to the right.
#    10
#      \
#       20
root = TreeNode(10)
root.right = TreeNode(20)

# Perform a left rotation to balance the tree.
# The new structure will be:
#    20
#   /
# 10
root = left_rotate(root)

# The root of the tree is now 20.
print("Root after left rotation:", root.key)
