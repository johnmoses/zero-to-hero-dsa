# Introduction to Trie Node - Python Example

class TrieNode:
    """
    Represents a node in the Trie data structure.
    Each node corresponds to a single character of a word.
    """
    def __init__(self):
        """
        Initializes the TrieNode.
        """
        # A dictionary that maps a character to a child TrieNode.
        # For example, self.children['a'] would point to the node for 'a'.
        self.children = {}
        # A boolean that is True if this node marks the end of a complete word.
        self.is_end_of_word = False

# N-ary tree node definition
class NaryTreeNode:
    """
    Represents a node in an N-ary tree, which is a tree where each
    node can have multiple children (not limited to two).
    """
    def __init__(self, data):
        """
        Initializes the NaryTreeNode.
        
        Args:
            data: The value or data to be stored in the node.
        """
        # The data stored at the node.
        self.data = data
        # A list containing all the child nodes of this node.
        self.children = []

print("Trie and N-ary node initialized.")
