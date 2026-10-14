# Union Find - Python example

# The UnionFind class is a data structure that keeps track of a set of elements partitioned into a number of disjoint (non-overlapping) subsets.
class UnionFind:
    # The __init__ method initializes the Union-Find data structure.
    # It takes an integer 'size' as input, which is the total number of elements.
    # Each element is initially in its own set, so the parent of each element is itself.
    # The rank is used to optimize the union operation.
    def __init__(self, size):
        # The parent array stores the parent of each element. Initially, each element is its own parent.
        self.parent = list(range(size))
        # The rank array is used to keep the tree flat during the union operation.
        self.rank = [0] * size

    # The find method returns the representative (or root) of the set containing element x.
    # It uses path compression to flatten the tree structure, which speeds up future find operations.
    def find(self, x):
        # If x is not the root of its set (i.e., its parent is not itself),
        # we recursively call find on its parent and update the parent of x to be the root.
        # This is the path compression part.
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        # Return the root of the set.
        return self.parent[x]

    # The union method merges the two sets containing elements x and y.
    def union(self, x, y):
        # Find the roots of the sets containing x and y.
        rootX = self.find(x)
        rootY = self.find(y)
        # If the roots are different, the elements are in different sets, so we merge them.
        if rootX != rootY:
            # We merge the smaller tree into the larger tree to keep the tree flat.
            # This is determined by the rank of the roots.
            if self.rank[rootX] > self.rank[rootY]:
                # If the rank of rootX is greater, make rootX the parent of rootY.
                self.parent[rootY] = rootX
            elif self.rank[rootX] < self.rank[rootY]:
                # If the rank of rootY is greater, make rootY the parent of rootX.
                self.parent[rootX] = rootY
            else:
                # If the ranks are equal, we can choose either as the parent.
                # We make rootX the parent of rootY and increment the rank of rootX.
                self.parent[rootY] = rootX
                self.rank[rootX] += 1

# This block of code demonstrates the usage of the UnionFind class.
if __name__ == "__main__":
    # Create a UnionFind instance with 5 elements (0, 1, 2, 3, 4).
    uf = UnionFind(5)
    # Merge the sets containing elements 0 and 1.
    uf.union(0, 1)
    # Merge the sets containing elements 1 and 2. Now 0, 1, and 2 are in the same set.
    uf.union(1, 2)
    # Check if 0 and 2 are in the same set. They should be, so this will print True.
    print(uf.find(0) == uf.find(2))  # Output: True
    # Check if 3 and 2 are in the same set. They are not, so this will print False.
    print(uf.find(3) == uf.find(2))  # Output: False
