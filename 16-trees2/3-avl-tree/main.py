# AVL Tree Node - Python Example

# Defines the structure of a node in the AVL Tree.
class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        # Height of the node, initialized to 1 for a new leaf node.
        self.height = 1

# A utility function to get the height of a node.
def get_height(node):
    # If the node is None, its height is 0.
    if not node:
        return 0
    return node.height

# Performs a right rotation on the subtree rooted with y.
def right_rotate(y):
    # Perform rotation
    x = y.left
    T2 = x.right

    # Update pointers
    x.right = y
    y.left = T2

    # Update heights of the affected nodes.
    y.height = max(get_height(y.left), get_height(y.right)) + 1
    x.height = max(get_height(x.left), get_height(x.right)) + 1

    # Return the new root of the subtree.
    return x

# Performs a left rotation on the subtree rooted with x.
def left_rotate(x):
    # Perform rotation
    y = x.right
    T2 = y.left

    # Update pointers
    y.left = x
    x.right = T2

    # Update heights of the affected nodes.
    x.height = max(get_height(x.left), get_height(x.right)) + 1
    y.height = max(get_height(y.left), get_height(y.right)) + 1

    # Return the new root of the subtree.
    return y

# Get the balance factor of a node.
def get_balance(node):
    # The balance factor is the height difference between the left and right subtrees.
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)

# Inserts a key into the AVL tree and maintains the balance.
def insert(node, key):
    # 1. Perform standard BST insertion.
    if not node:
        return AVLNode(key)
    if key < node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)

    # 2. Update the height of the ancestor node.
    node.height = 1 + max(get_height(node.left), get_height(node.right))

    # 3. Get the balance factor to check if this node became unbalanced.
    balance = get_balance(node)

    # 4. If the node is unbalanced, then try the 4 cases for rotation.

    # Case 1: Left Left (Insertion was in the left subtree of the left child)
    if balance > 1 and key < node.left.key:
        return right_rotate(node)

    # Case 2: Right Right (Insertion was in the right subtree of the right child)
    if balance < -1 and key > node.right.key:
        return left_rotate(node)

    # Case 3: Left Right (Insertion was in the right subtree of the left child)
    if balance > 1 and key > node.left.key:
        node.left = left_rotate(node.left)
        return right_rotate(node)

    # Case 4: Right Left (Insertion was in the left subtree of the right child)
    if balance < -1 and key < node.right.key:
        node.right = right_rotate(node.right)
        return left_rotate(node)

    # Return the (possibly new) root of the subtree.
    return node

# Usage example to build an AVL tree.
root = None
keys_to_insert = [10, 20, 30, 40, 50, 25]
for key in keys_to_insert:
    root = insert(root, key)

# After all insertions, the root's key might change due to rotations.
print("AVL tree root key:", root.key)