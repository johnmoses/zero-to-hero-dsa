// Trie (Prefix Tree) — see main.py for the full explanation and the
// PATTERN this teaches (a character-keyed tree; ops cost O(word length)).

#include <iostream>
#include <string>
#include <unordered_map>
#include <memory>
#include <cassert>

struct TrieNode {
    std::unordered_map<char, std::unique_ptr<TrieNode>> children;
    bool is_end = false;
};

class Trie {
    TrieNode root;

    const TrieNode* find(const std::string& prefix) const {
        const TrieNode* node = &root;
        for (char ch : prefix) {
            auto it = node->children.find(ch);
            if (it == node->children.end()) return nullptr;
            node = it->second.get();
        }
        return node;
    }

public:
    void insert(const std::string& word) {
        TrieNode* node = &root;
        for (char ch : word) {
            if (!node->children.count(ch)) node->children[ch] = std::make_unique<TrieNode>();
            node = node->children[ch].get();
        }
        node->is_end = true;
    }

    bool search(const std::string& word) const {
        const TrieNode* node = find(word);
        return node != nullptr && node->is_end;
    }

    bool starts_with(const std::string& prefix) const {
        return find(prefix) != nullptr;
    }
};

int main() {
    Trie trie;
    trie.insert("apple");
    assert(trie.search("apple"));
    assert(!trie.search("app"));
    assert(trie.starts_with("app"));
    assert(!trie.starts_with("apx"));
    assert(!trie.search("apple "));

    trie.insert("app");
    assert(trie.search("app"));
    assert(!trie.search("ap"));
    assert(trie.starts_with("a"));
    std::cout << "Trie (Prefix Tree): all asserts passed" << std::endl;
    return 0;
}
