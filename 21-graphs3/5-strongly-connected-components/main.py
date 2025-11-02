# Strongly Connected Components - Kosaraju's Algorithm - Python Example

from collections import defaultdict

def dfs(graph, v, visited, stack=None):
    """
    Performs a Depth First Search (DFS) traversal on the graph.

    Args:
        graph: The graph to traverse.
        v: The starting vertex for the DFS.
        visited: A set to keep track of visited vertices.
        stack: An optional list to store the vertices in finishing order.
    """
    visited.add(v)
    for nbr in graph[v]:
        if nbr not in visited:
            dfs(graph, nbr, visited, stack)
    if stack is not None:
        stack.append(v)

def reverse_graph(graph):
    """
    Reverses the direction of all edges in a directed graph.

    Args:
        graph: The graph to reverse.

    Returns:
        A new graph with all edges reversed.
    """
    rev = defaultdict(list)
    for u in graph:
        for v in graph[u]:
            rev[v].append(u)
    return rev

def kosaraju_scc(graph):
    """
    Finds the strongly connected components (SCCs) of a directed graph using Kosaraju's algorithm.

    Args:
        graph: The graph to find the SCCs of.

    Returns:
        A list of lists, where each inner list is a strongly connected component.
    """
    visited = set()
    stack = []

    # Step 1: Perform DFS on the original graph to get the finishing times of vertices.
    for vertex in graph:
        if vertex not in visited:
            dfs(graph, vertex, visited, stack)

    # Step 2: Reverse the graph.
    rev = reverse_graph(graph)
    visited.clear()
    sccs = []

    # Step 3: Perform DFS on the reversed graph in the order of decreasing finishing times.
    while stack:
        v = stack.pop()
        if v not in visited:
            comp = []
            # The second DFS will find the vertices in one SCC.
            dfs(rev, v, visited, comp)
            sccs.append(comp)

    return sccs

# Example graph
graph = {
    0: [1],
    1: [2],
    2: [0, 3],
    3: [4],
    4: []
}

# Find the strongly connected components
components = kosaraju_scc(graph)
print("Strongly connected components:", components)
