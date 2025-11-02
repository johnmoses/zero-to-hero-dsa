# Graph Representations - Python Example

# --- 1. Adjacency Matrix ---
# An adjacency matrix is a square matrix used to represent a finite graph.
# The elements of the matrix indicate whether pairs of vertices are adjacent or not.
# For an unweighted graph, adj_matrix[i][j] = 1 if there is an edge from vertex i to j, otherwise 0.
# This representation is useful for dense graphs but uses O(V^2) space, where V is the number of vertices.
# Since the matrix is symmetric (adj_matrix[i][j] == adj_matrix[j][i]), this represents an undirected graph.
adj_matrix = [
  # 0  1  2  3  (Vertices)
    [0, 1, 1, 0], # 0
    [1, 0, 1, 0], # 1
    [1, 1, 0, 1], # 2
    [0, 0, 1, 0]  # 3
]

# --- 2. Adjacency List ---
# An adjacency list represents a graph as a collection of lists.
# Each vertex has a list of its adjacent vertices (neighbors).
# This is the most common way to represent graphs, especially sparse ones,
# as it uses O(V + E) space, where E is the number of edges.
adj_list = {
    0: [1, 2],    # Vertex 0 is connected to vertices 1 and 2.
    1: [0, 2],    # Vertex 1 is connected to vertices 0 and 2.
    2: [0, 1, 3], # Vertex 2 is connected to vertices 0, 1, and 3.
    3: [2]        # Vertex 3 is connected to vertex 2.
}

# --- Accessing Information ---

# To check for an edge between vertex 1 and 2 using the matrix, you'd access adj_matrix[1][2].
# The following line prints the entire row for vertex 1, showing all its connections.
print("Connections of vertex 1 (matrix):", adj_matrix[1]) # Output: [1, 0, 1, 0] means 1 is connected to 0 and 2.

# To get all neighbors of a vertex using the list, you access the key.
# The following line prints the list of neighbors for vertex 1.
print("Neighbors of vertex 1 (list):", adj_list[1]) # Output: [0, 2]
