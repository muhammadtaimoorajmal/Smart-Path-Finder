"""
Final demonstration test for Smart Path Finder
"""
from src.graph import Graph
from src.algorithms.bfs import bfs_shortest_path
from src.algorithms.dfs import dfs_path_finder
from src.algorithms.dijkstra import dijkstra_shortest_path

def final_demo():
    print("=" * 60)
    print("        FINAL DEMONSTRATION - SMART PATH FINDER")
    print("=" * 60)
    
    # Create complex test graph
    g = Graph()
    
    # Add edges to create an interesting network
    edges = [
        ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1),
        ('B', 'D', 5), ('C', 'D', 8), ('C', 'E', 10),
        ('D', 'E', 2), ('D', 'F', 6), ('E', 'F', 3),
        ('A', 'F', 15)  # Direct but expensive connection
    ]
    
    for edge in edges:
        g.add_edge(edge[0], edge[1], edge[2])
    
    print("📊 Graph Structure:")
    print(g)
    
    # Test multiple scenarios
    test_cases = [
        ('A', 'F', "Shortest path from A to F"),
        ('B', 'E', "Cheapest path from B to E"), 
        ('C', 'D', "Direct connection C to D")
    ]
    
    for start, goal, description in test_cases:
        print(f"\n🔍 {description}")
        print("-" * 40)
        
        # BFS
        bfs_path, bfs_steps = bfs_shortest_path(g, start, goal)
        print(f"BFS     : Path: {bfs_path}, Steps: {bfs_steps}")
        
        # DFS  
        dfs_path, dfs_steps = dfs_path_finder(g, start, goal)
        print(f"DFS     : Path: {dfs_path}, Steps: {dfs_steps}")
        
        # Dijkstra
        dijkstra_path, cost, dijkstra_steps = dijkstra_shortest_path(g, start, goal)
        print(f"Dijkstra: Path: {dijkstra_path}, Cost: {cost}, Steps: {dijkstra_steps}")
    
    print("\n" + "=" * 60)
    print("✅ DEMONSTRATION COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    final_demo()