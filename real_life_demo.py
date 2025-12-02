"""
Real Life Demonstrations for Smart Path Finder
"""
from src.graph import Graph
from src.algorithms.bfs import bfs_shortest_path
from src.algorithms.dfs import dfs_path_finder
from src.algorithms.dijkstra import dijkstra_shortest_path

def campus_demo():
    """Demo: Finding routes in Riphah University"""
    print("🎓 CAMPUS NAVIGATION DEMO")
    print("=" * 50)
    
    g = Graph()
    
    # Campus locations with walking times
    campus_routes = [
        ('Main Gate', 'Admin Block', 2),
        ('Admin Block', 'CS Department', 3),
        ('Admin Block', 'Library', 4),
        ('CS Department', 'Library', 5),
        ('CS Department', 'Cafeteria', 4),
        ('Library', 'Cafeteria', 3),
        ('CS Department', 'Auditorium', 6),
        ('Library', 'Hostel', 7),
        ('Cafeteria', 'Parking', 2),
        ('Auditorium', 'Parking', 8),
        ('Hostel', 'Parking', 3)
    ]
    
    for route in campus_routes:
        g.add_edge(route[0], route[1], route[2])
    
    print("📍 Scenario: You're at Main Gate and need to reach Hostel")
    print("   Which algorithm finds the best route?\n")
    
    start, goal = 'Main Gate', 'Hostel'
    
    # Test all algorithms
    bfs_path, bfs_steps = bfs_shortest_path(g, start, goal)
    dfs_path, dfs_steps = dfs_path_finder(g, start, goal)
    dijkstra_path, dijkstra_cost, dijkstra_steps = dijkstra_shortest_path(g, start, goal)
    
    print(f"🚶 BFS Route     : {' → '.join(bfs_path)}")
    bfs_time = sum(g.get_neighbors(bfs_path[i])[bfs_path[i+1]] for i in range(len(bfs_path)-1))
    print(f"   ⏱️  Time: {bfs_time} minutes | 🔄 Steps: {bfs_steps}")
    
    print(f"🚶 DFS Route     : {' → '.join(dfs_path)}")
    dfs_time = sum(g.get_neighbors(dfs_path[i])[dfs_path[i+1]] for i in range(len(dfs_path)-1))
    print(f"   ⏱️  Time: {dfs_time} minutes | 🔄 Steps: {dfs_steps}")
    
    print(f"🚗 Dijkstra Route: {' → '.join(dijkstra_path)}")
    print(f"   ⏱️  Time: {dijkstra_cost} minutes (OPTIMAL) | 🔄 Steps: {dijkstra_steps}")
    
    print(f"\n💡 Conclusion: Dijkstra found the fastest route!")
    print("=" * 50)

def city_demo():
    """Demo: Islamabad city navigation"""
    print("\n🏙️ CITY NAVIGATION DEMO")
    print("=" * 50)
    
    g = Graph()
    
    # Islamabad locations with drive times
    city_routes = [
        ('Faisal Mosque', 'Centaurus Mall', 15),
        ('Faisal Mosque', 'Riphah Uni', 8),
        ('Riphah Uni', 'Blue Area', 10),
        ('Blue Area', 'Centaurus Mall', 5),
        ('Centaurus Mall', 'Bahria Town', 25),
        ('Blue Area', 'Airport', 20),
        ('Riphah Uni', 'DHA Phase 2', 12),
        ('DHA Phase 2', 'Airport', 18),
        ('Airport', 'Bahria Town', 30)
    ]
    
    for route in city_routes:
        g.add_edge(route[0], route[1], route[2])
    
    print("📍 Scenario: Travel from Faisal Mosque to Airport")
    print("   Find the quickest driving route\n")
    
    start, goal = 'Faisal Mosque', 'Airport'
    
    bfs_path, bfs_steps = bfs_shortest_path(g, start, goal)
    dijkstra_path, dijkstra_cost, dijkstra_steps = dijkstra_shortest_path(g, start, goal)
    
    print(f"🛣️  BFS Route     : {' → '.join(bfs_path)}")
    bfs_time = sum(g.get_neighbors(bfs_path[i])[bfs_path[i+1]] for i in range(len(bfs_path)-1))
    print(f"   ⏱️  Time: {bfs_time} minutes")
    
    print(f"🛣️  Dijkstra Route: {' → '.join(dijkstra_path)}")
    print(f"   ⏱️  Time: {dijkstra_cost} minutes (FASTEST)")
    
    time_saved = bfs_time - dijkstra_cost
    print(f"\n💡 Dijkstra saves {time_saved} minutes! That's smart navigation!")
    print("=" * 50)

if __name__ == "__main__":
    campus_demo()
    city_demo()
    
    print("\n🎉 Now run 'python run.py' to try the INTERACTIVE VISUALIZATION!")
    print("   You can click on locations and see paths in real-time! 🖱️")