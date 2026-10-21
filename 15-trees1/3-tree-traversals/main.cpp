// Tree Traversals — see main.py for the full explanation and the
// PATTERN this teaches (three DFS orders by when you record the node, plus BFS levels).

#include <iostream>
#include <vector>
#include <queue>
#include <cassert>

struct TreeNode {
    int data;
    TreeNode* left = nullptr;
    TreeNode* right = nullptr;
    TreeNode(int d) : data(d) {}
};

void inorder(TreeNode* node, std::vector<int>& out) {
    if (!node) return;
    inorder(node->left, out);
    out.push_back(node->data);
    inorder(node->right, out);
}

void preorder(TreeNode* node, std::vector<int>& out) {
    if (!node) return;
    out.push_back(node->data);
    preorder(node->left, out);
    preorder(node->right, out);
}

void postorder(TreeNode* node, std::vector<int>& out) {
    if (!node) return;
    postorder(node->left, out);
    postorder(node->right, out);
    out.push_back(node->data);
}

std::vector<int> level_order(TreeNode* root) {
    std::vector<int> out;
    if (!root) return out;
    std::queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front(); q.pop();
        out.push_back(node->data);
        if (node->left) q.push(node->left);
        if (node->right) q.push(node->right);
    }
    return out;
}

int main() {
    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    root->left->left = new TreeNode(4);
    root->left->right = new TreeNode(5);

    std::vector<int> in, pre, post;
    inorder(root, in); preorder(root, pre); postorder(root, post);
    assert((in == std::vector<int>{4, 2, 5, 1, 3}));
    assert((pre == std::vector<int>{1, 2, 4, 5, 3}));
    assert((post == std::vector<int>{4, 5, 2, 3, 1}));
    assert((level_order(root) == std::vector<int>{1, 2, 3, 4, 5}));

    std::vector<int> empty;
    inorder(nullptr, empty);
    assert(empty.empty());
    std::cout << "Tree Traversals: all asserts passed" << std::endl;
    return 0;
}
