# Bipartite Graph Check using BFS - Python Example

from collections import deque

def is_bipartite(graph):
    """
    Checks if a graph is bipartite using Breadth-First Search (BFS).

    A graph is bipartite if its vertices can be divided into two disjoint sets,
    'U' and 'V', such that every edge connects a vertex in 'U' to one in 'V'.

    Args:
        graph: The graph to check, represented as an adjacency list.

    Returns:
        True if the graph is bipartite, False otherwise.
    """
    color = {}  # Dictionary to store the color of each node (0 or 1)

    # Iterate through all nodes in the graph to handle disconnected components
    for node in graph:
        # If the node has not been colored yet, start a BFS from it
        if node not in color:
            queue = deque([node])
            color[node] = 0  # Assign the first color (0) to the starting node

            # Perform BFS
            while queue:
                u = queue.popleft()
                # Check all neighbors of the current node
                for v in graph[u]:
                    # If the neighbor has not been colored, color it with the opposite color
                    if v not in color:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    # If the neighbor has the same color as the current node, the graph is not bipartite
                    elif color[v] == color[u]:
                        return False
    # If the BFS completes for all components without finding any conflicts, the graph is bipartite
    return True

# Example of a bipartite graph
graph1 = {
    0: [1, 3],
    1: [0, 2],
    2: [1, 3],
    3: [0, 2]
}

# Example of a non-bipartite graph (a triangle)
graph2 = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}

print("Graph1 is bipartite:", is_bipartite(graph1))  # Expected output: True
print("Graph2 is bipartite:", is_bipartite(graph2))  # Expected output: False
