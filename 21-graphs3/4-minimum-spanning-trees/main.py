# Prim's Algorithm for MST - Python Example

import heapq

def prim_mst(graph):
    """
    Calculates the Minimum Spanning Tree (MST) for a given graph using Prim's algorithm.

    Args:
        graph: A dictionary representing the graph where keys are vertices and 
               values are lists of tuples (neighbor, weight).

    Returns:
        A tuple containing:
        - mst_edges: A list of tuples representing the edges in the MST (parent, vertex, weight).
        - total_weight: The sum of the weights of the edges in the MST.
    """
    start = 0  # Start the MST from vertex 0
    mst_set = set()  # A set to keep track of vertices included in the MST
    min_heap = [(0, start, -1)]  # A min-heap to store edges with their weights (weight, vertex, parent)
    mst_edges = []  # A list to store the edges of the MST
    total_weight = 0  # The total weight of the MST

    # Loop until the min-heap is empty or all vertices are in the MST
    while min_heap and len(mst_set) < len(graph):
        # Get the edge with the smallest weight from the min-heap
        weight, vertex, parent = heapq.heappop(min_heap)

        # If the vertex is already in the MST, skip it
        if vertex in mst_set:
            continue

        # Add the vertex to the MST set
        mst_set.add(vertex)

        # If the vertex has a parent, add the edge to the MST
        if parent != -1:
            mst_edges.append((parent, vertex, weight))
            total_weight += weight

        # Explore the neighbors of the current vertex
        for to, w in graph[vertex]:
            # If a neighbor is not in the MST, add it to the min-heap
            if to not in mst_set:
                heapq.heappush(min_heap, (w, to, vertex))

    return mst_edges, total_weight

# Example graph represented as an adjacency list
graph = {
    0: [(1, 2), (3, 6)],
    1: [(0, 2), (2, 3), (3, 8), (4, 5)],
    2: [(1, 3), (4, 7)],
    3: [(0, 6), (1, 8)],
    4: [(1, 5), (2, 7)]
}

# Calculate the MST and its total weight
edges, weight = prim_mst(graph)

# Print the results
print("Edges in MST:", edges)
print("Total weight of MST:", weight)
