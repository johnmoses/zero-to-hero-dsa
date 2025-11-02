# Topological Sorting - Python Example (DFS based)

def topological_sort_util(v, adj, visited, stack):
    """
    A recursive helper function that performs Depth First Search (DFS)
    to find the topological sort.

    Args:
        v: The current vertex being processed.
        adj: The adjacency list of the graph.
        visited: A list to keep track of visited vertices.
        stack: A list used to store the topological sort order.
    """
    # Mark the current node as visited.
    visited[v] = True
    
    # Recur for all the vertices adjacent to this vertex.
    for neighbor in adj[v]:
        if not visited[neighbor]:
            topological_sort_util(neighbor, adj, visited, stack)
            
    # After visiting all neighbors (and their descendants), push the current vertex to the stack.
    # This means a vertex is only added to the stack once all its dependencies are already in the stack.
    stack.append(v)

def construct_adj(V, edges):
    """
    A helper function to build an adjacency list from a list of edges.

    Args:
        V: The total number of vertices in the graph.
        edges: A list of tuples, where each tuple (u, v) represents a directed edge from u to v.

    Returns:
        An adjacency list representation of the graph.
    """
    adj = [[] for _ in range(V)]
    for u, v in edges:
        adj[u].append(v)
    return adj

def topological_sort(V, edges):
    """
    Performs topological sorting on a directed acyclic graph (DAG).

    Args:
        V: The total number of vertices (labeled 0 to V-1).
        edges: A list of tuples representing the directed edges.

    Returns:
        A list containing the topologically sorted vertices.
    """
    # Build the adjacency list for the graph.
    adj = construct_adj(V, edges)
    
    # Initialize data structures.
    visited = [False] * V
    stack = []
    
    # Call the recursive helper function for all vertices one by one.
    # The loop ensures that all disconnected components of the graph are visited.
    for i in range(V):
        if not visited[i]:
            topological_sort_util(i, adj, visited, stack)
            
    # The stack now contains vertices in reverse topological order.
    # Reverse the stack to get the correct topological sort.
    return stack[::-1]

# --- Example Usage ---

# Number of vertices in the graph.
V = 6

# List of directed edges (u, v) means an edge from vertex u to vertex v.
# This implies that task u must be completed before task v.
edges = [
    (2, 3), # Task 2 must be done before task 3
    (3, 1), # Task 3 must be done before task 1
    (4, 0), # etc.
    (4, 1),
    (5, 0),
    (5, 2)
]

# Get the topological sort order.
result = topological_sort(V, edges)

# A valid topological sort for this graph is [5, 4, 2, 3, 1, 0].
# This is one of several possible valid orderings.
print("Topological sort order:", result)
