#!/usr/bin/env python3
"""
PAKISTAN SMART NAVIGATOR - Realistic Navigation System
"""
import sys
import os

# Add the src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from visualization.traffic_visualizer import TrafficVisualizer
import random

def create_islamabad_rawalpindi_map(visualizer):
    """Create realistic Islamabad/Rawalpindi map with real locations"""
    print("🗺️ Creating Real Islamabad/Rawalpindi Map...")
    
    # Real locations with coordinates
    locations = {
        # Universities
        'Riphah International Uni': (300, 200),
        'NUST University': (600, 350),
        'Quaid-e-Azam Uni': (450, 150),
        'Air University': (550, 250),
        
        # Landmarks
        'Faisal Mosque': (400, 100),
        'Centaurus Mall': (500, 200),
        'Pakistan Monument': (350, 180),
        'Rawalpindi Saddar': (200, 400),
        'Islamabad Airport': (700, 300),
        'DHA Phase 2': (150, 300),
        'Bahria Town': (650, 450),
        
        # Major Intersections
        'Zero Point': (400, 250),
        'Faizabad': (300, 350),
        'IJP Road': (250, 280),
        'Kashmir Highway': (450, 300)
    }
    
    for location, pos in locations.items():
        visualizer.add_node(location, pos[0], pos[1])
    
    # Real road connections with approximate travel times (minutes)
    roads = [
        # University connections
        ('Riphah International Uni', 'Zero Point', 8),
        ('Riphah International Uni', 'Faizabad', 10),
        ('NUST University', 'Kashmir Highway', 5),
        ('NUST University', 'Islamabad Airport', 15),
        ('Quaid-e-Azam Uni', 'Faisal Mosque', 5),
        ('Quaid-e-Azam Uni', 'Zero Point', 8),
        ('Air University', 'Centaurus Mall', 10),
        
        # Major routes
        ('Faisal Mosque', 'Zero Point', 10),
        ('Zero Point', 'Faizabad', 12),
        ('Faizabad', 'Rawalpindi Saddar', 15),
        ('Faizabad', 'IJP Road', 8),
        ('Zero Point', 'Kashmir Highway', 5),
        ('Kashmir Highway', 'Islamabad Airport', 20),
        ('Kashmir Highway', 'Centaurus Mall', 8),
        ('Centaurus Mall', 'Bahria Town', 25),
        ('Rawalpindi Saddar', 'DHA Phase 2', 10),
        ('IJP Road', 'DHA Phase 2', 12),
        
        # Alternative routes
        ('Riphah International Uni', 'Pakistan Monument', 6),
        ('Pakistan Monument', 'Zero Point', 4),
        ('Air University', 'NUST University', 18),
        ('DHA Phase 2', 'Faizabad', 8)
    ]
    
    for road in roads:
        visualizer.add_edge(road[0], road[1], road[2])
    
    print("✅ Realistic Pakistan map created!")
    print("📍 Includes: Riphah, NUST, Faisal Mosque, Centaurus, etc.")

def simulate_rush_hour_traffic(visualizer):
    """Simulate realistic traffic patterns for Pakistan"""
    print("🚗 Setting up realistic Pakistani traffic patterns...")
    
    # Roads that are typically busy in Pakistan
    busy_roads = [
        ('Faizabad', 'Zero Point'),
        ('Zero Point', 'Faisal Mosque'),
        ('Faizabad', 'Rawalpindi Saddar'), 
        ('Centaurus Mall', 'Kashmir Highway'),
        ('IJP Road', 'Faizabad')
    ]
    
    # Make these roads initially busy
    for road in busy_roads:
        if road in visualizer.traffic_levels:
            visualizer.traffic_levels[road] = 1.8  # Heavy traffic
            visualizer.traffic_levels[(road[1], road[0])] = 1.8

def main_navigator():
    """Main function for Pakistan Smart Navigator"""
    print("=" * 70)
    print("           🗺️ PAKISTAN SMART NAVIGATOR 🚀")
    print("=" * 70)
    
    try:
        # Create traffic visualizer
        visualizer = TrafficVisualizer()
        
        # Create realistic Pakistan map
        create_islamabad_rawalpindi_map(visualizer)
        
        # Set up realistic traffic
        simulate_rush_hour_traffic(visualizer)
        
        print("\n🎯 REAL SCENARIOS TO TEST:")
        print("   1. 🎓 Riphah International Uni → NUST University")
        print("   2. 🕌 Faisal Mosque → Centaurus Mall") 
        print("   3. 🛫 Rawalpindi Saddar → Islamabad Airport")
        print("   4. 🏠 DHA Phase 2 → Bahria Town")
        
        print("\n🎮 HOW TO USE:")
        print("   • Left-click START location")
        print("   • Right-click DESTINATION") 
        print("   • Press SPACEBAR for optimal route")
        print("   • Watch traffic change in real-time!")
        
        print("\n🚦 TRAFFIC LEGEND:")
        print("   🟢 GREEN: Light traffic (25-40 km/h)")
        print("   🟡 YELLOW: Moderate traffic (15-25 km/h)")
        print("   🔴 RED: Heavy traffic (5-15 km/h)")
        
        print("=" * 70)
        
        # Run the navigation system
        visualizer.run()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n🇵🇰 Thank you for using Pakistan Smart Navigator!")

if __name__ == "__main__":
    main_navigator()