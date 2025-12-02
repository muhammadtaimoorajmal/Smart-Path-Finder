#!/usr/bin/env python3
"""
PAKISTAN REAL-TIME NAVIGATOR - Like Google Maps
"""
import sys
import os

# Add the src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from visualization.real_map import RealMapNavigator

def main():
    print("=" * 70)
    print("           🗺️ PAKISTAN REAL-TIME NAVIGATOR 🚀")
    print("=" * 70)
    print()
    print("🎯 FEATURES:")
    print("   • Real Pakistani locations (Universities, Landmarks, etc.)")
    print("   • Multiple route options with time comparisons")
    print("   • Distance and time savings calculations")
    print("   • Real map-like interface")
    print()
    print("💡 TRY THESE ROUTES:")
    print("   1. Riphah University → NUST University")
    print("   2. Faisal Mosque → Centaurus Mall")
    print("   3. Rawalpindi Saddar → Bahria Town")
    print()
    print("🎮 CONTROLS:")
    print("   • Click any TWO locations")
    print("   • Press SPACE to find routes")
    print("   • Press 1-9 to switch between route options")
    print("   • See time savings and distance for each route!")
    print("=" * 70)
    
    try:
        navigator = RealMapNavigator()
        navigator.run()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n🇵🇰 Thank you for using Pakistan Real-Time Navigator!")

if __name__ == "__main__":
    main()