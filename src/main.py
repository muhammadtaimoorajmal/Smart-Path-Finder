import math
import sys
from src.visualization.graph_visualizer import GraphVisualizer

def create_campus_map(visualizer):
    """Riphah University Campus Navigation"""
    print("🎓 Creating Riphah University Campus Map...")
    
    # Campus locations with coordinates
    locations = {
        'Main Gate': (400, 50),
        'Admin Block': (400, 120),
        'CS Department': (300, 200),
        'Library': (500, 200),
        'Cafeteria': (400, 280),
        'Auditorium': (200, 350),
        'Hostel': (600, 350),
        'Parking': (400, 400)
    }
    
    # Add nodes to visualizer
    for location, pos in locations.items():
        visualizer.add_node(location, pos[0], pos[1])
    
    # Add walking paths with approximate time in minutes
    paths = [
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
    
    for path in paths:
        visualizer.add_edge(path[0], path[1], path[2])

def create_city_map(visualizer):
    """Islamabad City Locations"""
    print("🏙️ Creating Islamabad City Map...")
    
    locations = {
        'Faisal Mosque': (200, 100),
        'Centaurus Mall': (500, 150),
        'DHA Phase 2': (100, 300),
        'Bahria Town': (600, 350),
        'Airport': (400, 400),
        'Riphah Uni': (300, 200),
        'Blue Area': (450, 250)
    }
    
    for location, pos in locations.items():
        visualizer.add_node(location, pos[0], pos[1])
    
    # Road connections with travel time in minutes
    roads = [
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
    
    for road in roads:
        visualizer.add_edge(road[0], road[1], road[2])

def create_delivery_map(visualizer):
    """Food Delivery Service Map"""
    print("🍕 Creating Food Delivery Map...")
    
    locations = {
        'Pizza Shop': (350, 100),
        'Student Hostel': (200, 250),
        'Faculty Colony': (500, 250),
        'Admin Staff': (350, 350),
        'Security Gate': (100, 400),
        'Sports Complex': (600, 400)
    }
    
    for location, pos in locations.items():
        visualizer.add_node(location, pos[0], pos[1])
    
    # Delivery routes with time in minutes
    routes = [
        ('Pizza Shop', 'Student Hostel', 8),
        ('Pizza Shop', 'Faculty Colony', 12),
        ('Student Hostel', 'Admin Staff', 10),
        ('Faculty Colony', 'Admin Staff', 6),
        ('Student Hostel', 'Security Gate', 5),
        ('Faculty Colony', 'Sports Complex', 15),
        ('Admin Staff', 'Security Gate', 8),
        ('Admin Staff', 'Sports Complex', 10)
    ]
    
    for route in routes:
        visualizer.add_edge(route[0], route[1], route[2])

def main():
    """Main function with real-life examples"""
    print("=" * 60)
    print("           🚀 SMART PATH FINDER - REAL LIFE EXAMPLES")
    print("=" * 60)
    
    try:
        visualizer = GraphVisualizer()
        
        print("\n📊 Choose a Real-Life Scenario:")
        print("1. 🎓 Campus Navigation (Riphah University)")
        print("2. 🏙️ City Navigation (Islamabad)") 
        print("3. 🍕 Food Delivery Routes")
        print("4. 🚦 City with TRAFFIC Simulation")
        
        # FIX: Get input BEFORE initializing Pygame display
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            create_campus_map(visualizer)
            print("\n🎯 TASK: Find fastest route from 'Main Gate' to 'Hostel'")
            
        elif choice == '2':
            create_city_map(visualizer)
            print("\n🎯 TASK: Find fastest route from 'Faisal Mosque' to 'Airport'")
            
        elif choice == '3':
            create_delivery_map(visualizer)
            print("\n🎯 TASK: Find optimal delivery route from 'Pizza Shop' to 'Sports Complex'")
            
        elif choice == '4':
            create_traffic_map(visualizer)  # We'll create this next!
            print("\n🎯 TASK: Find route avoiding TRAFFIC JAMS!")
            
        else:
            print("Invalid choice! Using campus map as default.")
            create_campus_map(visualizer)
        
        print("\n🎮 CONTROLS:")
        print("   Left Click  : Select Start Location")
        print("   Right Click : Select Destination") 
        print("   1, 2, 3     : BFS, DFS, Dijkstra Algorithms")
        print("   R           : Reset selection")
        print("   ESC         : Quit")
        print("\n💡 The optimal path will be highlighted in YELLOW!")
        print("=" * 60)
        
        # Run the visualization
        visualizer.run()
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        print("\nThank you for using Smart Path Finder! 👋")

# 🆕 NEW: Traffic Simulation Function
def create_traffic_map(visualizer):
    """City map with real-time traffic simulation"""
    print("🚦 Creating City Map with TRAFFIC Simulation...")
    
    locations = {
        'Home': (100, 100),
        'School': (400, 150),
        'Market': (200, 300),
        'Office': (500, 300),
        'Hospital': (300, 450),
        'Mall': (600, 450)
    }
    
    for location, pos in locations.items():
        visualizer.add_node(location, pos[0], pos[1])
    
    # Base travel times + traffic factors
    roads_with_traffic = [
        ('Home', 'School', 10),    # Usually clear
        ('Home', 'Market', 8),     # Medium traffic
        ('School', 'Market', 12),  # School zone - busy
        ('School', 'Office', 15),  # Highway - varies
        ('Market', 'Hospital', 10), # City center - heavy traffic
        ('Office', 'Mall', 8),     # Usually clear
        ('Hospital', 'Mall', 12),  # Medium traffic
        ('Market', 'Office', 20)   # CONGESTED ROAD - always busy!
    ]
    
    for road in roads_with_traffic:
        visualizer.add_edge(road[0], road[1], road[2])
    
    # Add traffic data to visualizer
    visualizer.traffic_data = {
        ('Market', 'Office'): "🚗🚗🚗 HEAVY TRAFFIC",
        ('School', 'Market'): "🚗🚗 MODERATE TRAFFIC", 
        ('Home', 'School'): "🚗 LIGHT TRAFFIC"
    }

if __name__ == "__main__":
    main()