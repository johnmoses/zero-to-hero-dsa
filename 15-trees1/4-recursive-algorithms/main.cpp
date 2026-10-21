// Recursive Tree Algorithms — see main.py for the full explanation and the
// PATTERN this teaches (solve for a node by combining answers for its children).

#include <iostream>
#include <algorithm>
#include <climits>
#include <cassert>

struct TreeNode {
    int data;
    TreeNode* left = nullptr;
    TreeNode* right = nullptr;
    TreeNode(int d) : data(d) {}
};

int height(TreeNode* node) {
    if (!node) return 0;
    return 1 + std::max(height(node->left), height(node->right));
}

int size(TreeNode* node) {
    if (!node) return 0;
    return 1 + size(node->left) + size(node->right);
}

int tree_max(TreeNode* node) {
    if (!node) return INT_MIN; // identity for max
    return std::max({node->data, tree_max(node->left), tree_max(node->right)});
}

int main() {
    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    root->left->left = new TreeNode(4);

    assert(height(root) == 3);
    assert(size(root) == 4);
    assert(tree_max(root) == 4);
    assert(height(nullptr) == 0);
    assert(size(new TreeNode(9)) == 1);
    assert(tree_max(new TreeNode(9)) == 9);
    std::cout << "Recursive Tree Algorithms: all asserts passed" << std::endl;
    return 0;
}
