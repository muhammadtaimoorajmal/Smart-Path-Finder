def dfs_path_finder(graph, start, goal):
    """
    Find a path between start and goal using DFS
    Returns the path and number of steps taken
    """
    if start not in graph.get_nodes() or goal not in graph.get_nodes():
        return None, 0
    
    # Stack for DFS: stores (current_node, path_so_far)
    stack = [(start, [start])]
    visited = set([start])
    steps = 0
    
    while stack:
        current_node, path = stack.pop()
        steps += 1
        
        # If we reached the goal, return the path and steps
        if current_node == goal:
            return path, steps
        
        # Explore all neighbors (in reverse order for consistent exploration)
        neighbors = list(graph.get_neighbors(current_node).keys())
        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                stack.append((neighbor, new_path))
    
    # No path found
    return None, steps