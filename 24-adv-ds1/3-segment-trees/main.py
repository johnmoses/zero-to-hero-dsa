# Segment Trees - Python example (Range Sum Query)

# The SegmentTree class provides a data structure that allows for efficient range queries and updates on an array.
# This specific implementation is for range sum queries.
class SegmentTree:
    # The __init__ method initializes the segment tree.
    # It takes the input data (an array) and builds the tree.
    def __init__(self, data):
        self.n = len(data)
        # The tree is stored in an array. The size is 4*n to be safe, as a complete binary tree of n leaves can have up to 4n-1 nodes.
        self.tree = [0] * (4 * self.n)
        # The build method is called to construct the segment tree from the input data.
        self.build(data, 0, 0, self.n - 1)

    # The build method recursively constructs the segment tree.
    # 'node' is the index of the current node in the 'tree' array.
    # 'start' and 'end' define the range of the original data that the current node represents.
    def build(self, data, node, start, end):
        # If the range contains a single element (a leaf node), store that element in the tree.
        if start == end:
            self.tree[node] = data[start]
        else:
            # Otherwise, the range is split into two halves.
            mid = (start + end) // 2
            # Recursively build the left child, which covers the first half of the range.
            self.build(data, 2 * node + 1, start, mid)
            # Recursively build the right child, which covers the second half of the range.
            self.build(data, 2 * node + 2, mid + 1, end)
            # The value of the current node is the sum of its children's values.
            self.tree[node] = self.tree[2 * node + 1] + self.tree[2 * node + 2]

    # The update method updates the value at a specific index 'idx' in the original data and propagates the change up the segment tree.
    def update(self, idx, val, node, start, end):
        # If the current node represents the index to be updated, update its value.
        if start == end:
            self.tree[node] = val
        else:
            mid = (start + end) // 2
            # If the index is in the left half, recursively update the left child.
            if idx <= mid:
                self.update(idx, val, 2 * node + 1, start, mid)
            # Otherwise, recursively update the right child.
            else:
                self.update(idx, val, 2 * node + 2, mid + 1, end)
            # After the child is updated, update the current node's value.
            self.tree[node] = self.tree[2 * node + 1] + self.tree[2 * node + 2]

    # The query method returns the sum of the elements in a given range [left, right].
    def query(self, left, right, node, start, end):
        # If the range represented by the current node is completely outside the query range, return 0.
        if right < start or left > end:
            return 0
        # If the range represented by the current node is completely inside the query range, return the value of the current node.
        if left <= start and end <= right:
            return self.tree[node]
        # If the range represented by the current node partially overlaps with the query range,
        # recursively query the left and right children and return the sum of their results.
        mid = (start + end) // 2
        lsum = self.query(left, right, 2 * node + 1, start, mid)
        rsum = self.query(left, right, 2 * node + 2, mid + 1, end)
        return lsum + rsum

# This block of code demonstrates the usage of the SegmentTree class.
if __name__ == "__main__":
    # The initial data array.
    data = [1, 3, 5, 7, 9, 11]
    # Create a SegmentTree instance with the data.
    seg_tree = SegmentTree(data)
    # Query the sum of the elements from index 1 to 3 (inclusive). The elements are 3, 5, 7. The sum is 15.
    print(seg_tree.query(1, 3, 0, 0, seg_tree.n - 1))  # Output: 15
    # Update the element at index 1 to have a value of 10. The data array conceptually becomes [1, 10, 5, 7, 9, 11].
    seg_tree.update(1, 10, 0, 0, seg_tree.n - 1)
    # Query the sum of the elements from index 1 to 3 again. The elements are now 10, 5, 7. The sum is 22.
    print(seg_tree.query(1, 3, 0, 0, seg_tree.n - 1))  # Output: 22
