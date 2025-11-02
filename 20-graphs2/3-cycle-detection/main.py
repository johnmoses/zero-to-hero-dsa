# Cycle Detection in Directed Graph - Python Example

def is_cyclic_util(graph, v, visited, rec_stack):
    """
    A recursive utility function to detect cycles in a subgraph reachable from v.

    Args:
        graph: The graph represented as an adjacency list.
        v: The current vertex being visited.
        visited: A set of all vertices visited so far in the entire traversal.
        rec_stack: A set of vertices currently in the recursion stack for the current DFS path.

    Returns:
        True if a cycle is detected, False otherwise.
    """
    # Mark the current node as visited and add it to the recursion stack.
    visited.add(v)
    rec_stack.add(v)

    # Recur for all the vertices adjacent to this vertex.
    for neighbor in graph.get(v, []):
        # If the neighbor has not been visited yet, then recur on it.
        if neighbor not in visited:
            if is_cyclic_util(graph, neighbor, visited, rec_stack):
                return True
        # If the neighbor is in the recursion stack, then there is a cycle (a back edge).
        elif neighbor in rec_stack:
            return True

    # The node is processed, remove it from the recursion stack before returning.
    # This "unwinds" the path, allowing other paths to be explored.
    rec_stack.remove(v)
    return False

def is_cyclic(graph):
    """
    Checks if a directed graph contains a cycle.

    Args:
        graph: The graph represented as an adjacency list.

    Returns:
        True if the graph contains a cycle, False otherwise.
    """
    visited = set()   # Keeps track of all visited nodes.
    rec_stack = set() # Keeps track of nodes in the current recursion path.

    # Call the recursive helper function to detect cycle in different DFS trees.
    # This loop handles disconnected graphs.
    for node in list(graph.keys()):
        if node not in visited:
            if is_cyclic_util(graph, node, visited, rec_stack):
                return True
    return False

# --- Example Graphs ---

# Example 1: Directed graph with a cycle
graph_with_cycle = {
    0: [1],
    1: [2],
    2: [0, 3], # Cycle: 0 -> 1 -> 2 -> 0
    3: []
}
print("Graph with cycle contains a cycle:", is_cyclic(graph_with_cycle)) # Expected: True

# Example 2: Directed graph without a cycle
graph_without_cycle = {
    0: [1],
    1: [2],
    2: [3]
}
print("Graph without cycle contains a cycle:", is_cyclic(graph_without_cycle)) # Expected: False

# The graph from the original prompt does not contain a cycle.
# Let's test it to confirm.
original_graph = {
    0: [1],
    1: [10],
    2: [0, 3],
}
print("Original prompt's graph contains a cycle:", is_cyclic(original_graph)) # Expected: False