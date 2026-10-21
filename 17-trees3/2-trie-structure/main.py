"""
Trie (Prefix Tree) — rebuild-it-cold walkthrough.

PATTERN:     a tree keyed by CHARACTERS — each node's children are the next possible
             letters, so words sharing a prefix share a path. Operations cost O(length
             of the word), independent of how many words are stored.
WHEN TO USE: autocomplete, prefix search, dictionary/spell-check, "words starting
             with...", word games. Signal: many strings + prefix queries.

API: insert(word), search(word) (exact word present?), starts_with(prefix).
  insert "apple"; search "apple" -> True; search "app" -> False; starts_with "app" -> True

KEY IDEA: walk the word char by char, creating child nodes as needed. A boolean
  is_end marks where a real word finishes — that's what separates "app is a stored
  word" from "app is only a prefix of apple". Prefix search just checks the path exists.
"""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _find(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end    # must be a marked word end

    def starts_with(self, prefix):
        return self._find(prefix) is not None      # path exists; end not required


if __name__ == "__main__":
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.search("app") is False         # prefix, not a stored word
    assert trie.starts_with("app") is True     # ...but it is a prefix
    assert trie.starts_with("apx") is False
    assert trie.search("apple ") is False      # trailing char -> different word

    trie.insert("app")
    assert trie.search("app") is True          # now it's a stored word too
    assert trie.search("ap") is False
    assert trie.starts_with("a") is True
    print("Trie (Prefix Tree): all asserts passed")
