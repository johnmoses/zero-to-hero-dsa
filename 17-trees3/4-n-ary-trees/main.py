# N-ary Tree Implementation and Level-Order Traversal - Python Example

from collections import deque

class NaryTreeNode:
    """
    Represents a node in an N-ary tree, where each node can have multiple children.
    """
    def __init__(self, data):
        """
        Initializes the N-ary tree node.
        
        Args:
            data: The value or data to be stored in the node.
        """
        self.data = data
        # A list to hold references to all child nodes.
        self.children = []

def level_order(root: NaryTreeNode):
    """
    Performs a level-order (breadth-first) traversal of an N-ary tree and prints the node data.

    Args:
        root: The root node of the N-ary tree.
    """
    # If the tree is empty, there's nothing to traverse.
    if not root:
        return
    
    # Create a queue for level-order traversal. A deque is efficient for appends and pops from both ends.
    # Start by adding the root node to the queue.
    queue = deque([root])
    
    # Continue the traversal as long as there are nodes in the queue.
    while queue:
        # Dequeue the node at the front of the queue.
        node = queue.popleft()
        
        # Print the data of the current node. 'end=" "' prints a space instead of a newline.
        print(node.data, end=" ")
        
        # Enqueue all children of the current node.
        for child in node.children:
            queue.append(child)

# --- Example Usage ---
# Create the structure of the N-ary tree:
#        1
#      / | \
#     2  3  4
#    / \
#   5   6

# Create the root node.
root = NaryTreeNode(1)

# Create child nodes for the first level.
child1 = NaryTreeNode(2)
child2 = NaryTreeNode(3)
child3 = NaryTreeNode(4)

# Assign children to the root node.
root.children = [child1, child2, child3]

# Assign children to the node '2'.
child1.children = [NaryTreeNode(5), NaryTreeNode(6)]

print("Level order traversal of N-ary tree:")
# Perform the level-order traversal starting from the root.
# Expected output: 1 2 3 4 5 6 
level_order(root)
