#!/usr/bin/env python3
"""
Traffic Simulation Demo - Like Google Maps with Live Traffic
"""
import sys
import os

# Add the src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from visualization.traffic_visualizer import TrafficVisualizer

def create_city_traffic_map(visualizer):
    """Create a city map with traffic simulation"""
    print("🏙️ Creating City Map with Traffic Simulation...")
    
    # City locations
    locations = {
        'Home': (150, 100),
        'Office': (650, 100),
        'Mall': (150, 500),
        'School': (650, 500),
        'Park': (400, 300),
        'Hospital': (400, 150)
    }
    
    for location, pos in locations.items():
        visualizer.add_node(location, pos[0], pos[1])
    
    # 🆕 FIXED: Roads with proper travel times (in minutes)
    roads = [
        ('Home', 'Hospital', 8),    # 8 minutes
        ('Home', 'Park', 12),       # 12 minutes
        ('Hospital', 'Office', 10), # 10 minutes
        ('Hospital', 'Park', 6),    # 6 minutes
        ('Park', 'Mall', 8),        # 8 minutes
        ('Park', 'School', 10),     # 10 minutes
        ('Office', 'School', 15),   # 15 minutes
        ('Mall', 'School', 8)       # 8 minutes
    ]
    
    for road in roads:
        visualizer.add_edge(road[0], road[1], road[2])  # 🆕 FIXED: Use road[2] for weight
    
    print("✅ City traffic map created!")
    print("🚦 Traffic will update automatically every 3 seconds!")

def main_traffic():
    """Main function for traffic simulation"""
    print("=" * 60)
    print("           🚦 GOOGLE MAPS-STYLE TRAFFIC SIMULATION")
    print("=" * 60)
    
    try:
        # Create traffic visualizer
        visualizer = TrafficVisualizer()
        
        # Create city map with traffic
        create_city_traffic_map(visualizer)
        
        print("\n🎮 HOW TO USE:")
        print("   1. Left-click START location (turns Green)")
        print("   2. Right-click DESTINATION (turns Red)")
        print("   3. Press SPACEBAR to find optimal route")
        print("   4. Watch traffic change colors every 3 seconds!")
        print("   5. Roads: Green=Fast, Yellow=Slow, Red=Very Slow")
        
        print("\n🎯 TRY THIS: Set Home as start, School as destination")
        print("   Watch how the optimal route changes with traffic!")
        print("=" * 60)
        
        # Run the traffic simulation
        visualizer.run()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n👋 Thank you for trying the traffic simulation!")

if __name__ == "__main__":
    main_traffic()