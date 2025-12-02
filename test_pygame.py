import pygame
import sys

def test_pygame():
    """Simple test to check if Pygame works"""
    print("🧪 Testing Pygame...")
    
    try:
        pygame.init()
        screen = pygame.display.set_mode((600, 400))
        pygame.display.set_caption("Pygame Test - Should Show Red Screen")
        
        # Fill with red color
        screen.fill((255, 0, 0))
        pygame.display.flip()
        
        print("✅ Pygame initialized successfully!")
        print("📺 You should see a RED window. Close it to continue.")
        
        # Keep window open
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
            
        pygame.quit()
        print("✅ Pygame test completed successfully!")
        
    except Exception as e:
        print(f"❌ Pygame error: {e}")

if __name__ == "__main__":
    test_pygame()