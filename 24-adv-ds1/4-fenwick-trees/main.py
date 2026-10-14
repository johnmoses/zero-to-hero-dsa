# Fenwick Trees - Python example

# The FenwickTree class, also known as a Binary Indexed Tree (BIT),
# is a data structure that can efficiently update elements and calculate prefix sums in an array.
class FenwickTree:
    # The __init__ method initializes the Fenwick tree.
    # It takes the size of the array as input.
    # The tree is 1-indexed, so its size is 'size + 1'.
    def __init__(self, size):
        self.size = size
        # The tree is initialized with all zeros.
        self.tree = [0] * (size + 1)

    # The update method adds 'delta' to the element at index 'idx'.
    # This change is propagated to all affected nodes in the tree.
    def update(self, idx, delta):
        # The loop continues as long as the index is within the bounds of the tree.
        while idx <= self.size:
            # Add the delta to the current node.
            self.tree[idx] += delta
            # Move to the next affected node.
            # 'idx & (-idx)' gives the value of the least significant bit of 'idx'.
            # Adding this to 'idx' moves to the parent node in the Fenwick tree's implicit structure.
            idx += idx & (-idx)

    # The query method returns the prefix sum up to index 'idx' (i.e., the sum of elements from 1 to idx).
    def query(self, idx):
        result = 0
        # The loop continues as long as the index is greater than 0.
        while idx > 0:
            # Add the value of the current node to the result.
            result += self.tree[idx]
            # Move to the next node that contributes to the prefix sum.
            # 'idx & (-idx)' gives the value of the least significant bit of 'idx'.
            # Subtracting this from 'idx' moves to the next node in the prefix sum calculation.
            idx -= idx & (-idx)
        return result

# This block of code demonstrates the usage of the FenwickTree class.
if __name__ == "__main__":
    # Create a FenwickTree instance for an array of size 6.
    ft = FenwickTree(6)
    # The initial data array.
    data = [1, 3, 5, 7, 9, 11]
    # Build the Fenwick tree by updating it with the values from the data array.
    # Note that the Fenwick tree is 1-indexed, so we use enumerate starting from 1.
    for i, val in enumerate(data, 1):
        ft.update(i, val)

    # Query the prefix sum up to index 3. This is the sum of the first 3 elements (1 + 3 + 5 = 9).
    print(ft.query(3))  # Output: 9 (sum of first 3 elements)
    # Increment the 3rd element by 2. The new value of the 3rd element is 5 + 2 = 7.
    ft.update(3, 2)
    # Query the prefix sum up to index 3 again. The sum is now 1 + 3 + 7 = 11.
    print(ft.query(3))  # Output: 11
