from collections import deque
from src.graph import Graph

def bfs_shortest_path(graph, start, goal):
    """
    Find the shortest path between start and goal using BFS
    Returns the path and number of steps taken
    """
    if start not in graph.get_nodes() or goal not in graph.get_nodes():
        return None, 0
    
    # Queue for BFS: stores (current_node, path_so_far)
    queue = deque([(start, [start])])
    visited = set([start])
    steps = 0
    
    while queue:
        current_node, path = queue.popleft()
        steps += 1
        
        # If we reached the goal, return the path and steps
        if current_node == goal:
            return path, steps
        
        # Explore all neighbors
        for neighbor in graph.get_neighbors(current_node):
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append((neighbor, new_path))
    
    # No path found
    return None, steps