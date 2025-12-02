import pygame
import math
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.graph import Graph
from src.algorithms.bfs import bfs_shortest_path
from src.algorithms.dfs import dfs_path_finder
from src.algorithms.dijkstra import dijkstra_shortest_path

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
GRAY = (200, 200, 200)
YELLOW = (255, 255, 0)
PURPLE = (180, 0, 180)

class GraphVisualizer:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        
        # Initialize Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Smart Path Finder - Working Version")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 24)
        self.small_font = pygame.font.SysFont('Arial', 18)
        
        self.graph = Graph()
        self.node_positions = {}
        self.selected_algorithm = "BFS"
        self.start_node = None
        self.goal_node = None
        self.current_path = None
        
        print("✅ Pygame visualization ready!")
    
    def add_node(self, node, x, y):
        """Add a node at specific coordinates"""
        self.graph.add_node(node)
        self.node_positions[node] = (x, y)
    
    def add_edge(self, node1, node2, weight=1):
        """Add an edge between two nodes"""
        self.graph.add_edge(node1, node2, weight)
    
    def draw_graph(self):
        """Draw the entire graph on the screen"""
        # Fill background
        self.screen.fill(WHITE)
        
        # Draw edges first (so they appear behind nodes)
        for node, neighbors in self.graph.adjacency_list.items():
            for neighbor, weight in neighbors.items():
                if node in self.node_positions and neighbor in self.node_positions:
                    start_pos = self.node_positions[node]
                    end_pos = self.node_positions[neighbor]
                    
                    # Draw the edge line
                    pygame.draw.line(self.screen, BLACK, start_pos, end_pos, 2)
                    
                    # Draw weight in the middle
                    mid_x = (start_pos[0] + end_pos[0]) // 2
                    mid_y = (start_pos[1] + end_pos[1]) // 2
                    weight_text = self.small_font.render(str(weight), True, BLUE)
                    self.screen.blit(weight_text, (mid_x - 10, mid_y - 10))
        
        # Draw nodes on top of edges
        for node, pos in self.node_positions.items():
            # Determine node color
            if node == self.start_node:
                color = GREEN  # Start node
            elif node == self.goal_node:
                color = RED    # Goal node
            elif self.current_path and node in self.current_path:
                color = YELLOW # Path node
            else:
                color = GRAY   # Normal node
            
            # Draw node circle
            pygame.draw.circle(self.screen, color, pos, 20)
            pygame.draw.circle(self.screen, BLACK, pos, 20, 2)  # Border
            
            # Draw node label
            node_text = self.small_font.render(node, True, BLACK)
            text_rect = node_text.get_rect(center=pos)
            self.screen.blit(node_text, text_rect)
        
        # Draw info panel
        self.draw_info_panel()
    
    def draw_info_panel(self):
        """Draw information and controls"""
        # Algorithm info
        algo_text = self.font.render(f"Algorithm: {self.selected_algorithm}", True, BLACK)
        self.screen.blit(algo_text, (10, 10))
        
        # Start and goal info
        start_text = self.small_font.render(f"Start: {self.start_node if self.start_node else 'None'}", True, GREEN)
        goal_text = self.small_font.render(f"Goal: {self.goal_node if self.goal_node else 'None'}", True, RED)
        self.screen.blit(start_text, (10, 40))
        self.screen.blit(goal_text, (10, 60))
        
        # Path info
        if self.current_path:
            path_text = self.small_font.render(f"Path: {' → '.join(self.current_path)}", True, BLUE)
            self.screen.blit(path_text, (10, 85))
        
        # Controls
        controls = [
            "CONTROLS:",
            "Left Click: Select Start",
            "Right Click: Select Goal", 
            "1: BFS  2: DFS  3: Dijkstra",
            "R: Reset  ESC: Quit"
        ]
        
        for i, text in enumerate(controls):
            control_text = self.small_font.render(text, True, BLACK)
            self.screen.blit(control_text, (10, self.height - 120 + i * 20))
    
    def find_node_at_position(self, pos):
        """Find which node is at given screen position"""
        for node, node_pos in self.node_positions.items():
            distance = math.sqrt((pos[0] - node_pos[0])**2 + (pos[1] - node_pos[1])**2)
            if distance <= 20:  # Within node radius
                return node
        return None
    
    def run_algorithm(self):
        """Run the selected algorithm and highlight the path"""
        if not self.start_node or not self.goal_node:
            print("❌ Please select both start and goal nodes first!")
            return
        
        print(f"\n🔍 Running {self.selected_algorithm}...")
        
        if self.selected_algorithm == "BFS":
            path, steps = bfs_shortest_path(self.graph, self.start_node, self.goal_node)
            self.current_path = path
            if path:
                cost = sum(self.graph.get_neighbors(path[i])[path[i+1]] for i in range(len(path)-1))
                print(f"✅ BFS found path: {' → '.join(path)}")
                print(f"   Cost: {cost} | Steps: {steps}")
            else:
                print("❌ No path found!")
                
        elif self.selected_algorithm == "DFS":
            path, steps = dfs_path_finder(self.graph, self.start_node, self.goal_node)
            self.current_path = path
            if path:
                cost = sum(self.graph.get_neighbors(path[i])[path[i+1]] for i in range(len(path)-1))
                print(f"✅ DFS found path: {' → '.join(path)}")
                print(f"   Cost: {cost} | Steps: {steps}")
            else:
                print("❌ No path found!")
                
        elif self.selected_algorithm == "Dijkstra":
            path, cost, steps = dijkstra_shortest_path(self.graph, self.start_node, self.goal_node)
            self.current_path = path
            if path:
                print(f"✅ Dijkstra found path: {' → '.join(path)}")
                print(f"   Cost: {cost} (Optimal) | Steps: {steps}")
            else:
                print("❌ No path found!")
    
    def reset(self):
        """Reset the visualization"""
        self.start_node = None
        self.goal_node = None
        self.current_path = None
        print("🔄 Visualization reset")
    
    def run(self):
        """Main game loop - FIXED VERSION"""
        running = True
        print("🖥️  Visualization started! Close window or press ESC to exit.")
        
        while running:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # Get mouse position
                    mouse_pos = pygame.mouse.get_pos()
                    clicked_node = self.find_node_at_position(mouse_pos)
                    
                    if clicked_node:
                        if event.button == 1:  # Left click
                            self.start_node = clicked_node
                            print(f"🎯 Start node: {clicked_node}")
                        elif event.button == 3:  # Right click
                            self.goal_node = clicked_node
                            print(f"🎯 Goal node: {clicked_node}")
                        
                        # If both selected, run algorithm
                        if self.start_node and self.goal_node:
                            self.run_algorithm()
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        self.selected_algorithm = "BFS"
                        print("🔷 Algorithm: BFS")
                        if self.start_node and self.goal_node:
                            self.run_algorithm()
                    elif event.key == pygame.K_2:
                        self.selected_algorithm = "DFS"
                        print("🟣 Algorithm: DFS")
                        if self.start_node and self.goal_node:
                            self.run_algorithm()
                    elif event.key == pygame.K_3:
                        self.selected_algorithm = "Dijkstra"
                        print("🟠 Algorithm: Dijkstra")
                        if self.start_node and self.goal_node:
                            self.run_algorithm()
                    elif event.key == pygame.K_r:
                        self.reset()
                    elif event.key == pygame.K_ESCAPE:
                        running = False
            
            # Draw everything
            self.draw_graph()
            
            # Update display
            pygame.display.flip()
            
            # Cap at 60 FPS
            self.clock.tick(60)
        
        # Clean up
        pygame.quit()
        print("👋 Visualization closed.")