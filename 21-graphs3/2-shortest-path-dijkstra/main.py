# Dijkstra's Algorithm - Python Example

import heapq

def dijkstra(graph, start):
    # Create a min-heap to store vertices that are being processed.
    # The heap stores tuples of (distance, vertex).
    heap = [(0, start)]
    
    # Initialize a dictionary to store the shortest distance from the start vertex to every other vertex.
    # Initially, all distances are set to infinity.
    distances = {vertex: float('inf') for vertex in graph}
    
    # The distance from the start vertex to itself is 0.
    distances[start] = 0

    # Loop until the heap is empty, meaning all reachable vertices have been processed.
    while heap:
        # Pop the vertex with the smallest distance from the heap.
        current_dist, current_vertex = heapq.heappop(heap)

        # If the popped vertex's distance is greater than the known shortest distance,
        # it means we have found a shorter path already. Skip this iteration.
        if current_dist > distances[current_vertex]:
            continue

        # Iterate over the neighbors of the current vertex.
        for neighbor, weight in graph[current_vertex]:
            # Calculate the distance to the neighbor through the current vertex.
            distance = current_dist + weight
            
            # If the new distance is shorter than the known distance to the neighbor,
            # update the shortest distance and push the neighbor to the heap.
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    # Return the dictionary of shortest distances.
    return distances

# Example graph represented as an adjacency list.
# The keys are vertices, and the values are lists of tuples,
# where each tuple contains a neighbor vertex and the weight of the edge.
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}

# Run Dijkstra's algorithm starting from vertex 'A'.
distances = dijkstra(graph, 'A')

# Print the shortest distances from 'A' to all other vertices.
print("Shortest distances from A:", distances)