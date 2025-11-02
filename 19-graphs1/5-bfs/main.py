# Breadth-First Search (BFS) - Python Example

# Import deque for an efficient queue implementation (O(1) for append and popleft).
from collections import deque

def bfs(graph, start):
    """
    Performs an iterative Breadth-First Search (BFS) traversal on a graph.
    BFS explores the graph level by level.

    Args:
        graph: The graph represented as an adjacency list (dictionary).
        start: The starting node for the traversal.
    """
    # A set to keep track of all visited nodes to avoid cycles and redundant processing.
    visited = set()
    
    # A queue to manage the nodes to visit. Initialize it with the starting node.
    queue = deque([start])
    
    # Mark the starting node as visited immediately.
    visited.add(start)
    
    # Loop as long as there are nodes in the queue to process.
    while queue:
        # Dequeue a vertex from the front of the queue (First-In, First-Out).
        node = queue.popleft()
        print(node, end=" ")
        
        # Get all adjacent vertices of the dequeued vertex.
        for neighbor in graph.get(node, []):
            # If a neighbor has not been visited, mark it as visited and enqueue it.
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Example graph represented as an adjacency list.
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": []
}

# Start the BFS traversal from node "A".
print("BFS traversal starting from A:")
bfs(graph, "A")
# Expected output: A B C D
# BFS visits the starting node (A), then all its neighbors (B, C),
# then their unvisited neighbors (D), proceeding level by level.
