import pygame
import math
import random
import time
import sys
import os

# Add parent directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from graph import Graph
from algorithms.dijkstra import dijkstra_shortest_path

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (50, 205, 50)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (30, 144, 255)
GRAY = (169, 169, 169)
ORANGE = (255, 165, 0)

class TrafficVisualizer:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        
        # Initialize Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("🚦 Smart Path Finder - Live Traffic Simulation")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 24)
        self.small_font = pygame.font.SysFont('Arial', 18)
        
        self.graph = Graph()
        self.node_positions = {}
        self.start_node = None
        self.goal_node = None
        self.current_path = None
        self.traffic_levels = {}  # Store live traffic data
        self.last_update = 0
        self.update_interval = 3  # Update traffic every 3 seconds
        
        print("✅ Traffic simulation ready!")
        print("🚦 Traffic colors: Green=Fast, Yellow=Slow, Red=Very Slow")
    
    def add_node(self, node, x, y):
        """Add a node at specific coordinates"""
        self.graph.add_node(node)
        self.node_positions[node] = (x, y)
    
    def add_edge(self, node1, node2, base_time):
        """Add an edge between two nodes"""
        self.graph.add_edge(node1, node2, base_time)
        # Initialize traffic level (1.0 = normal, >1.0 = traffic)
        self.traffic_levels[(node1, node2)] = 1.0
        self.traffic_levels[(node2, node1)] = 1.0
    
    def update_traffic(self):
        """Simulate real-time traffic changes"""
        current_time = time.time()
        if current_time - self.last_update > self.update_interval:
            self.last_update = current_time
            
            for edge in list(self.traffic_levels.keys()):
                # Random traffic fluctuations - some roads get busier
                traffic_change = random.uniform(-0.2, 0.4)
                new_level = max(0.7, min(2.5, self.traffic_levels[edge] + traffic_change))
                self.traffic_levels[edge] = round(new_level, 1)
                
            # Print traffic update to console
            print("🔄 Traffic updated! Some roads changed...")
    
    def get_traffic_color(self, traffic_level):
        """Get color based on traffic level"""
        if traffic_level < 1.2:
            return GREEN  # Light traffic
        elif traffic_level < 1.8:
            return YELLOW  # Moderate traffic
        else:
            return RED  # Heavy traffic
    
    def get_traffic_description(self, traffic_level):
        """Get traffic description"""
        if traffic_level < 1.2:
            return "LIGHT"
        elif traffic_level < 1.8:
            return "MODERATE"
        else:
            return "HEAVY"
    
    def draw_graph(self):
        """Draw the graph with traffic visualization"""
        # Fill background
        self.screen.fill(WHITE)
        
        # Update traffic simulation
        self.update_traffic()
        
        # Draw edges with traffic colors
        for node, neighbors in self.graph.adjacency_list.items():
            for neighbor, base_time in neighbors.items():
                if node in self.node_positions and neighbor in self.node_positions:
                    start_pos = self.node_positions[node]
                    end_pos = self.node_positions[neighbor]
                    
                    # Get current traffic level
                    traffic_level = self.traffic_levels.get((node, neighbor), 1.0)
                    traffic_color = self.get_traffic_color(traffic_level)
                    
                    # Calculate current travel time with traffic
                    current_time = int(base_time * traffic_level)
                    
                    # Draw line with traffic color and width
                    line_width = 5 if traffic_level > 1.5 else 3
                    pygame.draw.line(self.screen, traffic_color, start_pos, end_pos, line_width)
                    
                    # Draw travel time
                    mid_x = (start_pos[0] + end_pos[0]) // 2
                    mid_y = (start_pos[1] + end_pos[1]) // 2
                    time_text = self.small_font.render(f"{current_time}min", True, BLUE)
                    self.screen.blit(time_text, (mid_x - 15, mid_y - 10))
        
        # Draw nodes on top
        for node, pos in self.node_positions.items():
            # Determine node color
            if node == self.start_node:
                color = GREEN  # Start node
            elif node == self.goal_node:
                color = RED    # Goal node
            elif self.current_path and node in self.current_path:
                color = BLUE   # Path node
            else:
                color = GRAY   # Normal node
            
            # Draw node circle
            pygame.draw.circle(self.screen, color, pos, 25)
            pygame.draw.circle(self.screen, BLACK, pos, 25, 2)  # Border
            
            # Draw node label
            node_text = self.small_font.render(node, True, BLACK)
            text_rect = node_text.get_rect(center=pos)
            self.screen.blit(node_text, text_rect)
        
        # Draw info panel
        self.draw_info_panel()
    
    def draw_info_panel(self):
        """Draw information and traffic legend"""
        # Title
        title_text = self.font.render("🚦 LIVE TRAFFIC SIMULATION", True, BLACK)
        self.screen.blit(title_text, (10, 10))
        
        # Start and goal info
        start_text = self.small_font.render(f"Start: {self.start_node if self.start_node else 'None'}", True, GREEN)
        goal_text = self.small_font.render(f"Goal: {self.goal_node if self.goal_node else 'None'}", True, RED)
        self.screen.blit(start_text, (10, 40))
        self.screen.blit(goal_text, (10, 60))
        
        # Current path info
        if self.current_path:
            total_time = sum(self.graph.get_neighbors(self.current_path[i])[self.current_path[i+1]] * 
                           self.traffic_levels.get((self.current_path[i], self.current_path[i+1]), 1.0)
                           for i in range(len(self.current_path)-1))
            
            path_text = self.small_font.render(f"Optimal Route: {' → '.join(self.current_path)}", True, BLUE)
            time_text = self.small_font.render(f"Total with Traffic: {int(total_time)} minutes", True, RED)
            self.screen.blit(path_text, (10, 85))
            self.screen.blit(time_text, (10, 105))
        
        # Traffic legend
        self.draw_traffic_legend()
        
        # Controls
        controls = [
            "CONTROLS:",
            "Left Click: Select Start",
            "Right Click: Select Goal", 
            "SPACE: Find Optimal Route (Avoids Traffic)",
            "R: Reset  ESC: Quit"
        ]
        
        for i, text in enumerate(controls):
            control_text = self.small_font.render(text, True, BLACK)
            self.screen.blit(control_text, (10, self.height - 120 + i * 20))
    
    def draw_traffic_legend(self):
        """Draw traffic condition legend"""
        legend_y = 130
        legend_title = self.small_font.render("TRAFFIC CONDITIONS:", True, BLACK)
        self.screen.blit(legend_title, (10, legend_y))
        
        # Traffic levels with examples
        levels = [
            (GREEN, "LIGHT TRAFFIC", "Fast movement"),
            (YELLOW, "MODERATE TRAFFIC", "Some delays"), 
            (RED, "HEAVY TRAFFIC", "Major delays")
        ]
        
        for i, (color, level, desc) in enumerate(levels):
            y_pos = legend_y + 25 + i * 40
            # Color box
            pygame.draw.rect(self.screen, color, (10, y_pos, 20, 15))
            # Level text
            level_text = self.small_font.render(level, True, BLACK)
            self.screen.blit(level_text, (35, y_pos))
            # Description
            desc_text = self.small_font.render(desc, True, GRAY)
            self.screen.blit(desc_text, (35, y_pos + 15))
    
    def find_optimal_route_with_traffic(self):
        """Find route considering current traffic conditions"""
        if not self.start_node or not self.goal_node:
            print("❌ Please select both start and goal nodes first!")
            return
        
        print(f"\n🚦 Finding optimal route considering CURRENT TRAFFIC...")
        
        # Create temporary graph with current traffic times
        temp_graph = Graph()
        
        # Copy all nodes
        for node in self.graph.get_nodes():
            temp_graph.add_node(node)
        
        # Add edges with current traffic-adjusted times
        for node, neighbors in self.graph.adjacency_list.items():
            for neighbor, base_time in neighbors.items():
                traffic_level = self.traffic_levels.get((node, neighbor), 1.0)
                current_time = int(base_time * traffic_level)
                temp_graph.add_edge(node, neighbor, current_time)
        
        # Use Dijkstra on traffic-adjusted graph
        path, cost, steps = dijkstra_shortest_path(temp_graph, self.start_node, self.goal_node)
        self.current_path = path
        
        if path:
            print(f"✅ Optimal route found!")
            print(f"📍 Path: {' → '.join(path)}")
            print(f"⏱️  Time with current traffic: {cost} minutes")
            
            # Show traffic details for each segment
            print("🚗 Route details:")
            for i in range(len(path)-1):
                edge = (path[i], path[i+1])
                traffic_level = self.traffic_levels.get(edge, 1.0)
                traffic_desc = self.get_traffic_description(traffic_level)
                base_time = self.graph.get_neighbors(path[i])[path[i+1]]
                current_time = int(base_time * traffic_level)
                print(f"   {path[i]} → {path[i+1]}: {current_time}min ({traffic_desc} traffic)")
        else:
            print("❌ No path found!")
    
    def find_node_at_position(self, pos):
        """Find which node is at given screen position"""
        for node, node_pos in self.node_positions.items():
            distance = math.sqrt((pos[0] - node_pos[0])**2 + (pos[1] - node_pos[1])**2)
            if distance <= 25:  # Within node radius
                return node
        return None
    
    def run(self):
        """Main game loop for traffic simulation"""
        running = True
        print("🖥️  Traffic simulation started! Close window or press ESC to exit.")
        print("💡 Watch roads change color as traffic updates every 3 seconds!")
        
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
                            print(f"🎯 Start: {clicked_node}")
                        elif event.button == 3:  # Right click
                            self.goal_node = clicked_node
                            print(f"🎯 Destination: {clicked_node}")
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        # Find optimal route considering traffic
                        self.find_optimal_route_with_traffic()
                    elif event.key == pygame.K_r:
                        self.start_node = None
                        self.goal_node = None
                        self.current_path = None
                        print("🔄 Simulation reset")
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
        print("👋 Traffic simulation closed.")