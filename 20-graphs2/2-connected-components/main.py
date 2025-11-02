# Connected Components - Python Example (Undirected graph)

# This function performs a standard Depth First Search (DFS) traversal starting from a given node.
# Note: This function is defined but not actually used in the connected_components logic below.
# The logic is instead integrated into the dfs_collect function.
def dfs(graph, node, visited):
    visited.add(node)
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

def connected_components(graph):
    """
    Finds all connected components in a given undirected graph.

    Args:
        graph: The graph represented as an adjacency list (dictionary).

    Returns:
        A list of lists, where each inner list contains the nodes of one
        connected component.
    """
    visited = set()
    components = []
    # Iterate over every node in the graph.
    for node in graph.keys():
        # If the node has not been visited yet, it means we have found a new component.
        if node not in visited:
            # This list will store all nodes belonging to the new component.
            comp = []
            # Start a DFS from this node to find all nodes connected to it.
            dfs_collect(graph, node, visited, comp)
            # Once all nodes in the component are found, add the component to our list.
            components.append(comp)
    return components

def dfs_collect(graph, node, visited, comp):
    """
    A recursive DFS function that collects all nodes in the current component.

    Args:
        graph: The graph (adjacency list).
        node: The current node to visit.
        visited: A set of all nodes that have already been visited.
        comp: The list to store nodes of the current component.
    """
    # Mark the current node as visited and add it to the current component's list.
    visited.add(node)
    comp.append(node)
    # Explore all neighbors of the current node.
    for neighbor in graph.get(node, []):
        # If the neighbor hasn't been visited, recursively call the function on it.
        if neighbor not in visited:
            dfs_collect(graph, neighbor, visited, comp)

# Example graph represented as an adjacency list.
# A key represents a node, and its value is a list of its neighbors.
graph = {
    0: [1],
    1: [0, 2],
    2: [11], # Node 2 is connected to node 11.
    3: []    # Node 3 is an isolated node.
    # Note: Node 11 is part of the graph through the edge from 2,
    # but it is not a key itself, so it has no outgoing edges.
    # The algorithm will correctly handle this and place it in the same component as 2.
}

# Find and print the connected components of the graph.
print("Connected Components:", connected_components(graph))
# Expected Output: Connected Components: [[0, 1, 2, 11], [3]]
