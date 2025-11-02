from collections import deque

def topological_sort(graph):
    """
    Performs a topological sort on a Directed Acyclic Graph (DAG).

    Args:
      graph: A dictionary representing the graph as an adjacency list.
             Example: {'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': []}

    Returns:
      A list containing the topologically sorted nodes, or None if the graph has a cycle.
    """
    # --- 1. Calculate in-degrees for all nodes ---
    # The in-degree is the number of incoming edges for a node.
    in_degree = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            if neighbor in in_degree:
                in_degree[neighbor] += 1

    # --- 2. Initialize the queue ---
    # Add all nodes with an in-degree of 0 to the queue. These are the starting points.
    queue = deque([node for node in in_degree if in_degree[node] == 0])

    # This list will store the final sorted order
    topological_order = []

    # --- 3. Process nodes in the queue ---
    while queue:
        # Dequeue a node with an in-degree of 0
        node = queue.popleft()
        topological_order.append(node)

        # For each neighbor of the dequeued node, decrease its in-degree
        for neighbor in graph[node]:
            if neighbor in in_degree:
                in_degree[neighbor] -= 1
                # If a neighbor's in-degree becomes 0, it's ready to be processed
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

    # --- 4. Check for cycles ---
    # If the number of nodes in the sorted list is equal to the total number of nodes,
    # the sort was successful. Otherwise, the graph contains a cycle.
    if len(topological_order) == len(graph):
        return topological_order
    else:
        # A cycle was detected, so a topological sort is not possible.
        return None

# --- Example Usage ---
if __name__ == "__main__":
    # Example graph representing task dependencies (e.g., A must be done before B)
    # 5 -> 0
    # 5 -> 2
    # 4 -> 0
    # 4 -> 1
    # 2 -> 3
    # 3 -> 1
    dependency_graph = {
        0: [],
        1: [],
        2: [3],
        3: [1],
        4: [0, 1],
        5: [0, 2]
    }

    print("Graph (Adjacency List):", dependency_graph)
    sorted_nodes = topological_sort(dependency_graph)

    if sorted_nodes:
        print("Topological Sort Order:", sorted_nodes)
        # One possible valid output: [4, 5, 0, 2, 3, 1]
        # Another possible valid output: [5, 4, 2, 0, 3, 1]
    else:
        print("The graph contains a cycle, so a topological sort is not possible.")

    # Example with a cycle
    cyclic_graph = {
        'A': ['B'],
        'B': ['C'],
        'C': ['A'] # This edge creates a cycle A -> B -> C -> A
    }
    print("\nCyclic Graph:", cyclic_graph)
    sorted_nodes_cyclic = topological_sort(cyclic_graph)
    if not sorted_nodes_cyclic:
        print("The graph contains a cycle, so a topological sort is not possible.")
