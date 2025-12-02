import heapq
from src.graph import Graph

def dijkstra_shortest_path(graph, start, goal):
    """
    Find the shortest path between start and goal using Dijkstra's algorithm
    Returns the path, total cost, and number of steps taken
    """
    if start not in graph.get_nodes() or goal not in graph.get_nodes():
        return None, float('inf'), 0
    
    # Priority queue: (current_cost, current_node, path_so_far)
    pq = [(0, start, [start])]
    # Track minimum costs to reach each node
    min_costs = {node: float('inf') for node in graph.get_nodes()}
    min_costs[start] = 0
    visited = set()
    steps = 0
    
    while pq:
        current_cost, current_node, path = heapq.heappop(pq)
        steps += 1
        
        # Skip if we found a better path to this node already
        if current_cost > min_costs[current_node]:
            continue
        
        # If we reached the goal, return the result
        if current_node == goal:
            return path, current_cost, steps
        
        # Skip if already visited with optimal cost
        if current_node in visited:
            continue
            
        visited.add(current_node)
        
        # Explore all neighbors
        for neighbor, weight in graph.get_neighbors(current_node).items():
            new_cost = current_cost + weight
            
            # If we found a better path to the neighbor
            if new_cost < min_costs[neighbor]:
                min_costs[neighbor] = new_cost
                new_path = path + [neighbor]
                heapq.heappush(pq, (new_cost, neighbor, new_path))
    
    # No path found
    return None, float('inf'), steps