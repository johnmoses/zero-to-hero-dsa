# Basic BST Node - Python Example

# Defines the structure of a node in the Binary Search Tree.
class BSTNode:
    def __init__(self, data):
        # Each node contains data, a pointer to the left child, and a pointer to the right child.
        self.data = data
        self.left = None
        self.right = None

# Simple insertion maintaining BST property
# This function inserts a new key into the BST.
def insert(root, key):
    # If the tree is empty, return a new node.
    if root is None:
        return BSTNode(key)
    # If the key is smaller than the root's data, insert in the left subtree.
    if key < root.data:
        root.left = insert(root.left, key)
    # If the key is greater than or equal to the root's data, insert in the right subtree.
    else:
        root.right = insert(root.right, key)
    return root

# Initialize an empty tree.
root = None
# A list of values to be inserted into the BST.
for val in [10, 5, 15, 3, 7, 13, 17]:
    # Insert each value into the tree.
    root = insert(root, val)
# Print the root of the constructed BST to confirm creation.
print("BST constructed with root:", root.data)
