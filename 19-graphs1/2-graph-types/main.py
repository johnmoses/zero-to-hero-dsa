# Graph Types - Python Example

# --- Directed Graph ---
# In a directed graph, edges have a direction.
# This adjacency list represents a graph where A -> B and B -> C.
# The edge from A to B does not imply an edge from B to A.
directed_graph = {
    "A": ["B"],  # Node "A" has a directed edge to node "B".
    "B": ["C"],  # Node "B" has a directed edge to node "C".
    "C": []      # Node "C" has no outgoing edges.
}

# --- Weighted Graph (Undirected) ---
# In a weighted graph, edges have a numerical weight or cost associated with them.
# In an undirected graph, an edge between A and B is bidirectional.
# This adjacency list stores neighbors as tuples of (neighbor, weight).
weighted_graph = {
    "A": [("B", 4), ("C", 3)],  # Edge A-B has weight 4, A-C has weight 3.
    "B": [("A", 4), ("C", 1)],  # Edge B-A has weight 4, B-C has weight 1.
    "C": [("A", 3), ("B", 1)]   # Edge C-A has weight 3, C-B has weight 1.
}

# --- Output ---

# Print the list of nodes that node "A" has a directed edge to.
print("Directed graph edges from A:", directed_graph["A"])

# Print the list of neighbors of "A" along with the weights of the edges.
print("Weighted edges from A:", weighted_graph["A"])
