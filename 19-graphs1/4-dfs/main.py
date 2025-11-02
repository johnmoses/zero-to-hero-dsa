# Depth-First Search (DFS) - Python Example

def dfs(graph, node, visited=None):
    """
    Performs a recursive Depth-First Search (DFS) traversal on a graph.

    Args:
        graph: The graph represented as an adjacency list (dictionary).
        node: The starting node for the traversal.
        visited: A set to keep track of visited nodes to prevent cycles and redundant visits.
                 It's initialized to None and created on the first call.
    """
    # Initialize the visited set on the first call.
    # This is a standard Python pattern to handle mutable default arguments.
    if visited is None:
        visited = set()
    
    # Mark the current node as visited and print it.
    visited.add(node)
    print(node, end=" ")
    
    # Recur for all the vertices adjacent to this vertex that have not been visited yet.
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            # The recursive call explores the neighbor's path to its full depth
            # before backtracking to the next neighbor.
            dfs(graph, neighbor, visited)

# Example graph represented as an adjacency list.
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": []
}

# Start the DFS traversal from node "A".
print("DFS traversal starting from A:")
dfs(graph, "A")
# Expected output could be: A B D C 
# (The exact order of visiting neighbors like B and C can vary based on dictionary implementation details,
# but the depth-first nature remains).
