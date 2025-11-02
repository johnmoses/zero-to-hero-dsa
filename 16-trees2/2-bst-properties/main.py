# BST Property Check - Python Example

# Defines the structure of a node in the Binary Search Tree.
class BSTNode:
    def __init__(self, data):
        # Each node contains data, a pointer to the left child, and a pointer to the right child.
        self.data = data
        self.left = None
        self.right = None

# This function checks if a binary tree is a valid Binary Search Tree (BST).
def is_bst(root, min_val=float('-inf'), max_val=float('inf')):
    # An empty tree is a valid BST.
    if root is None:
        return True
    # The current node's data must be within the valid range (min_val, max_val).
    if not (min_val < root.data < max_val):
        return False
    # Recursively check the left and right subtrees, updating the valid range.
    # For the left subtree, the max_val becomes the current node's data.
    # For the right subtree, the min_val becomes the current node's data.
    return (is_bst(root.left, min_val, root.data) and
            is_bst(root.right, root.data, max_val))

# Manually construct a binary tree.
root = BSTNode(10)
root.left = BSTNode(5)
root.right = BSTNode(15)
root.left.left = BSTNode(3)
root.left.right = BSTNode(7)

# Check if the constructed tree is a valid BST and print the result.
print("Is BST:", is_bst(root))