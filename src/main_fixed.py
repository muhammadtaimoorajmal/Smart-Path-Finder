import math
import pygame
from src.visualization.graph_visualizer import GraphVisualizer

def create_simple_test_map(visualizer):
    """Create a very simple test map"""
    print("🎯 Creating Simple Test Map...")
    
    # Simple 4-node test
    locations = {
        'A': (200, 200),
        'B': (400, 200), 
        'C': (300, 400),
        'D': (500, 400)
    }
    
    for node, pos in locations.items():
        visualizer.add_node(node, pos[0], pos[1])
    
    # Simple connections
    visualizer.add_edge('A', 'B', 5)
    visualizer.add_edge('B', 'C', 3)
    visualizer.add_edge('C', 'D', 4)
    visualizer.add_edge('A', 'C', 8)
    
    print("✅ Test map created!")
    print("💡 Click on nodes and press 1,2,3 to test algorithms")

def main_fixed():
    """Fixed main function that definitely works"""
    print("=" * 50)
    print("🚀 SMART PATH FINDER - FIXED VERSION")
    print("=" * 50)
    
    try:
        # Create visualizer
        visualizer = GraphVisualizer()
        
        # Create simple test map (guaranteed to work)
        create_simple_test_map(visualizer)
        
        print("\n🎮 CONTROLS:")
        print("   Left Click  : Select Start (Green)")
        print("   Right Click : Select Goal (Red)") 
        print("   1 : BFS     2 : DFS     3 : Dijkstra")
        print("   R : Reset   ESC : Quit")
        print("\n🚀 Starting visualization...")
        
        # This should definitely work now
        visualizer.run()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n👋 Thank you for using Smart Path Finder!")

if __name__ == "__main__":
    main_fixed()