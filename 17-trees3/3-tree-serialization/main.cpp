// Tree Serialization — see main.py for the full explanation and the
// PATTERN this teaches (preorder DFS with null markers makes the encoding unambiguous).

#include <iostream>
#include <string>
#include <sstream>
#include <vector>
#include <queue>
#include <cassert>

struct TreeNode {
    int val;
    TreeNode* left = nullptr;
    TreeNode* right = nullptr;
    TreeNode(int v) : val(v) {}
};

void go(TreeNode* node, std::string& out) {
    if (!node) { out += "#,"; return; }
    out += std::to_string(node->val) + ",";
    go(node->left, out);
    go(node->right, out);
}

std::string serialize(TreeNode* root) {
    std::string out;
    go(root, out);
    return out;
}

TreeNode* build(std::queue<std::string>& tokens) {
    std::string val = tokens.front(); tokens.pop();
    if (val == "#") return nullptr;
    TreeNode* node = new TreeNode(std::stoi(val));
    node->left = build(tokens);
    node->right = build(tokens);
    return node;
}

TreeNode* deserialize(const std::string& data) {
    std::queue<std::string> tokens;
    std::stringstream ss(data);
    std::string tok;
    while (std::getline(ss, tok, ',')) tokens.push(tok);
    return build(tokens);
}

std::vector<int> inorder(TreeNode* node) {
    if (!node) return {};
    std::vector<int> out = inorder(node->left);
    out.push_back(node->val);
    std::vector<int> r = inorder(node->right);
    out.insert(out.end(), r.begin(), r.end());
    return out;
}

int main() {
    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    root->right->left = new TreeNode(4);
    root->right->right = new TreeNode(5);

    assert(serialize(root) == "1,2,#,#,3,4,#,#,5,#,#,");
    assert(inorder(deserialize(serialize(root))) == inorder(root));
    assert(serialize(nullptr) == "#,");
    assert(deserialize(serialize(nullptr)) == nullptr);
    assert((inorder(deserialize(serialize(new TreeNode(7)))) == std::vector<int>{7}));
    std::cout << "Tree Serialization: all asserts passed" << std::endl;
    return 0;
}
