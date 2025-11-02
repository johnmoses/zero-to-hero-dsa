# Trie Structure - Python Example

class TrieNode:
    """
    Represents a node in the Trie data structure.
    """
    def __init__(self):
        """
        Initializes the TrieNode.
        """
        # Dictionary to store child nodes for each character.
        self.children = {}
        # Flag to mark the end of a word.
        self.is_end_of_word = False

class Trie:
    """
    A Trie data structure for efficient string storage and retrieval.
    """
    def __init__(self):
        """
        Initializes the Trie with a root node.
        """
        # The root node of the Trie, which is an empty TrieNode.
        self.root = TrieNode()

    def insert(self, word: str):
        """
        Inserts a word into the Trie.

        Args:
            word: The string to be inserted.
        """
        # Start from the root node.
        node = self.root
        # Traverse the Trie for each character in the word.
        for ch in word:
            # If the character is not a child of the current node, create a new node.
            if ch not in node.children:
                node.children[ch] = TrieNode()
            # Move to the child node.
            node = node.children[ch]
        # After the last character, mark the current node as the end of a word.
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """
        Searches for a word in the Trie.

        Args:
            word: The string to search for.

        Returns:
            True if the word exists in the Trie, False otherwise.
        """
        # Start from the root node.
        node = self.root
        # Traverse the Trie for each character in the word.
        for ch in word:
            # If a character is not found, the word doesn't exist.
            if ch not in node.children:
                return False
            # Move to the next node.
            node = node.children[ch]
        # The word is found only if the final node is marked as the end of a word.
        return node.is_end_of_word

# --- Example Usage ---

# Create a new Trie instance.
trie = Trie()

# Insert a word into the Trie.
trie.insert("apple")

# Search for the word "apple" (should be True).
print("Search 'apple':", trie.search("apple"))

# Search for the prefix "app" (should be False, as it's not a complete word).
print("Search 'app':", trie.search("app"))