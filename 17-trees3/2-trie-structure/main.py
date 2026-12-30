"""
Trie (Prefix Tree) — rebuild-it-cold walkthrough.

SCENARIO:    A search box checks, on every keystroke, whether any of 50,000 product names starts
             with what has been typed. Scanning all names on each keystroke costs the number of
             names; a trie answers in a number of steps equal to the prefix length. The trie is
             built once, by one pass over the names.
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


def scenario_demo():
    """Real-world scenario: prefix check on every keystroke over 50,000 product names."""
    import random
    rng = random.Random(14)
    letters = "abcdefghijklmnoprstuvwxy"                     # no q or z, so the typed prefix will miss
    names = ["".join(rng.choice(letters) for _ in range(rng.randint(5, 10))) for _ in range(50_000)]

    typed = "qzxv"                                           # user types q, z, x, v
    naive_checks = 0
    for end in range(1, len(typed) + 1):                     # obvious approach: scan every name
        prefix = typed[:end]
        for name in names:
            naive_checks += 1
            if name.startswith(prefix):
                break

    trie = Trie()
    build_steps = 0
    for name in names:
        trie.insert(name)
        build_steps += len(name)                             # one node step per character, paid once
    answers = [trie.starts_with(typed[:end]) for end in range(1, len(typed) + 1)]
    assert answers == [False] * 4                            # same answer as the scan
    assert trie.starts_with(names[123][:3]) and trie.search(names[123])
    lookup_steps = sum(range(1, len(typed) + 1))             # at most 1+2+3+4 node hops
    assert naive_checks > 1000 * lookup_steps
    print(f"measured: scan checks = {naive_checks:,} | trie lookup <= {lookup_steps} hops (one-time build = {build_steps:,} steps)")
    return {"names": 50_000, "naive": naive_checks, "pattern": lookup_steps, "build": build_steps}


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
    scenario_demo()
    print("Trie (Prefix Tree): all asserts passed")
