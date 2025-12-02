from src.graph import Graph
from src.algorithms.bfs import bfs_shortest_path
from src.algorithms.dfs import dfs_path_finder
from src.algorithms.dijkstra import dijkstra_shortest_path

def test_algorithms():
    # Create the same test graph
    g = Graph()
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'C', 1)
    g.add_edge('B', 'D', 5)
    g.add_edge('C', 'D', 8)
    
    print("=== Testing BFS ===")
    bfs_path, bfs_steps = bfs_shortest_path(g, 'A', 'D')
    print(f"BFS Path: {bfs_path}, Steps: {bfs_steps}")
    
    print("\n=== Testing DFS ===")
    dfs_path, dfs_steps = dfs_path_finder(g, 'A', 'D')
    print(f"DFS Path: {dfs_path}, Steps: {dfs_steps}")
    
    print("\n=== Testing Dijkstra ===")
    dijkstra_path, dijkstra_cost, dijkstra_steps = dijkstra_shortest_path(g, 'A', 'D')
    print(f"Dijkstra Path: {dijkstra_path}, Cost: {dijkstra_cost}, Steps: {dijkstra_steps}")
    
    print("\n=== Algorithm Comparison ===")
    print(f"BFS found path in {bfs_steps} steps")
    print(f"DFS found path in {dfs_steps} steps") 
    print(f"Dijkstra found optimal path (cost: {dijkstra_cost}) in {dijkstra_steps} steps")

if __name__ == "__main__":
    test_algorithms()