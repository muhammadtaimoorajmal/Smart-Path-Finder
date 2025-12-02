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
PURPLE = (147, 112, 219)

class AdvancedTrafficVisualizer:
    def __init__(self, width=1000, height=700):
        self.width = width
        self.height = height
        
        # Initialize Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("🇵🇰 Pakistan Smart Navigator - Advanced")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 20)
        self.small_font = pygame.font.SysFont('Arial', 16)
        self.title_font = pygame.font.SysFont('Arial', 28, bold=True)
        
        self.graph = Graph()
        self.node_positions = {}
        self.start_node = None
        self.goal_node = None
        self.current_path = None
        self.alternate_paths = []
        self.traffic_levels = {}
        self.last_update = 0
        self.update_interval = 4  # Update traffic every 4 seconds
        self.total_travel_time = 0
        self.route_options = []
        
        print("✅ Advanced Pakistan Navigator ready!")
    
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
        """Simulate realistic traffic changes"""
        current_time = time.time()
        if current_time - self.last_update > self.update_interval:
            self.last_update = current_time
            
            for edge in list(self.traffic_levels.keys()):
                # More realistic traffic patterns
                if random.random() < 0.3:  # 30% chance of traffic change
                    traffic_change = random.uniform(-0.15, 0.25)
                    new_level = max(0.8, min(2.2, self.traffic_levels[edge] + traffic_change))
                    self.traffic_levels[edge] = round(new_level, 1)
            
            print("🔄 Traffic conditions updated...")
    
    def get_traffic_color(self, traffic_level):
        """Get color based on traffic level"""
        if traffic_level < 1.2:
            return GREEN  # Light traffic
        elif traffic_level < 1.6:
            return YELLOW  # Moderate traffic
        else:
            return RED  # Heavy traffic
    
    def get_traffic_speed(self, traffic_level):
        """Convert traffic level to approximate speed"""
        if traffic_level < 1.2:
            return "40-60 km/h"
        elif traffic_level < 1.6:
            return "20-40 km/h"
        else:
            return "5-20 km/h"
    
    def find_multiple_routes(self):
        """Find multiple route options"""
        if not self.start_node or not self.goal_node:
            return []
        
        self.route_options = []
        
        # Method 1: Fastest route (considering traffic)
        temp_graph = Graph()
        for node in self.graph.get_nodes():
            temp_graph.add_node(node)
        for node, neighbors in self.graph.adjacency_list.items():
            for neighbor, base_time in neighbors.items():
                traffic_level = self.traffic_levels.get((node, neighbor), 1.0)
                current_time = int(base_time * traffic_level)
                temp_graph.add_edge(node, neighbor, current_time)
        
        fastest_path, fastest_time, _ = dijkstra_shortest_path(temp_graph, self.start_node, self.goal_node)
        if fastest_path:
            self.route_options.append(("🚀 FASTEST", fastest_path, fastest_time))
        
        # Method 2: Shortest distance (ignore traffic)
        shortest_path, shortest_time, _ = dijkstra_shortest_path(self.graph, self.start_node, self.goal_node)
        if shortest_path and shortest_path != fastest_path:
            # Calculate actual time with traffic
            actual_time = sum(self.graph.get_neighbors(shortest_path[i])[shortest_path[i+1]] * 
                            self.traffic_levels.get((shortest_path[i], shortest_path[i+1]), 1.0)
                            for i in range(len(shortest_path)-1))
            self.route_options.append(("📏 SHORTEST", shortest_path, int(actual_time)))
        
        return self.route_options
    
    def draw_graph(self):
        """Draw the advanced graph with traffic visualization"""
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
                    line_width = 6 if traffic_level > 1.4 else 4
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
            pygame.draw.circle(self.screen, color, pos, 20)
            pygame.draw.circle(self.screen, BLACK, pos, 20, 2)
            
            # Draw node label (abbreviated for long names)
            display_name = node.split()[0] if len(node) > 12 else node
            node_text = self.small_font.render(display_name, True, BLACK)
            text_rect = node_text.get_rect(center=pos)
            self.screen.blit(node_text, text_rect)
        
        # Draw info panel
        self.draw_info_panel()
    
    def draw_info_panel(self):
        """Draw advanced information panel"""
        # Title
        title_text = self.title_font.render("🇵🇰 Pakistan Smart Navigator", True, BLUE)
        self.screen.blit(title_text, (10, 10))
        
        # Current selection
        start_text = self.font.render(f"📍 START: {self.start_node if self.start_node else 'Select'}", True, GREEN)
        goal_text = self.font.render(f"🎯 GOAL: {self.goal_node if self.goal_node else 'Select'}", True, RED)
        self.screen.blit(start_text, (10, 50))
        self.screen.blit(goal_text, (10, 75))
        
        # Route information
        if self.current_path and self.route_options:
            route_text = self.font.render(f"🛣️ ACTIVE ROUTE: {' → '.join([node.split()[0] for node in self.current_path])}", True, PURPLE)
            self.screen.blit(route_text, (10, 105))
            
            # Show ETA
            total_time = sum(self.graph.get_neighbors(self.current_path[i])[self.current_path[i+1]] * 
                           self.traffic_levels.get((self.current_path[i], self.current_path[i+1]), 1.0)
                           for i in range(len(self.current_path)-1))
            
            eta_text = self.font.render(f"⏱️ ETA: {int(total_time)} minutes", True, ORANGE)
            self.screen.blit(eta_text, (10, 130))
        
        # Route options
        if self.route_options:
            options_text = self.font.render("🚦 ROUTE OPTIONS:", True, BLACK)
            self.screen.blit(options_text, (10, 160))
            
            for i, (route_type, path, time) in enumerate(self.route_options):
                option_text = self.small_font.render(f"{i+1}. {route_type}: {time} min", True, BLUE)
                self.screen.blit(option_text, (20, 185 + i * 20))
        
        # Traffic legend
        self.draw_traffic_legend()
        
        # Controls
        self.draw_controls()
    
    def draw_traffic_legend(self):
        """Draw traffic condition legend"""
        legend_y = 250
        legend_title = self.font.render("🚦 LIVE TRAFFIC CONDITIONS:", True, BLACK)
        self.screen.blit(legend_title, (10, legend_y))
        
        # Traffic levels with speeds
        levels = [
            (GREEN, "LIGHT TRAFFIC", "40-60 km/h", "Fast movement"),
            (YELLOW, "MODERATE TRAFFIC", "20-40 km/h", "Some delays"), 
            (RED, "HEAVY TRAFFIC", "5-20 km/h", "Major delays")
        ]
        
        for i, (color, level, speed, desc) in enumerate(levels):
            y_pos = legend_y + 30 + i * 45
            # Color box
            pygame.draw.rect(self.screen, color, (10, y_pos, 20, 15))
            # Level text
            level_text = self.small_font.render(level, True, BLACK)
            self.screen.blit(level_text, (35, y_pos))
            # Speed
            speed_text = self.small_font.render(speed, True, BLUE)
            self.screen.blit(speed_text, (35, y_pos + 15))
            # Description
            desc_text = self.small_font.render(desc, True, GRAY)
            self.screen.blit(desc_text, (35, y_pos + 30))
    
    def draw_controls(self):
        """Draw control instructions"""
        controls_y = self.height - 150
        controls_title = self.font.render("🎮 CONTROLS:", True, BLACK)
        self.screen.blit(controls_title, (10, controls_y))
        
        controls = [
            "Left Click: Select Start Location",
            "Right Click: Select Destination", 
            "SPACE: Find Optimal Route",
            "1,2,3: Select Route Option",
            "R: Reset  ESC: Quit"
        ]
        
        for i, text in enumerate(controls):
            control_text = self.small_font.render(text, True, BLACK)
            self.screen.blit(control_text, (20, controls_y + 25 + i * 20))
    
    def find_optimal_route(self):
        """Find the best route considering traffic"""
        if not self.start_node or not self.goal_node:
            print("❌ Please select both start and goal locations!")
            return
        
        print(f"\n🗺️ Finding best route: {self.start_node} → {self.goal_node}")
        
        # Find multiple route options
        routes = self.find_multiple_routes()
        
        if routes:
            # Select the fastest route by default
            fastest_route = min(routes, key=lambda x: x[2])
            self.current_path = fastest_route[1]
            self.total_travel_time = fastest_route[2]
            
            print(f"✅ Found {len(routes)} route options:")
            for i, (route_type, path, time) in enumerate(routes):
                print(f"   {i+1}. {route_type}: {time} minutes")
                print(f"      Path: {' → '.join([node.split()[0] for node in path])}")
            
            print(f"🎯 Selected: {fastest_route[0]} route ({fastest_route[2]} minutes)")
        else:
            print("❌ No route found between selected locations!")
    
    def select_route_option(self, option_index):
        """Select a specific route option"""
        if 0 <= option_index < len(self.route_options):
            route_type, path, time = self.route_options[option_index]
            self.current_path = path
            self.total_travel_time = time
            print(f"🔄 Selected: {route_type} route ({time} minutes)")
    
    def find_node_at_position(self, pos):
        """Find which node is at given screen position"""
        for node, node_pos in self.node_positions.items():
            distance = math.sqrt((pos[0] - node_pos[0])**2 + (pos[1] - node_pos[1])**2)
            if distance <= 25:
                return node
        return None
    
    def run(self):
        """Main game loop for advanced navigation"""
        running = True
        print("🖥️  Pakistan Smart Navigator started!")
        print("💡 Real traffic simulation active - routes update automatically!")
        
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
                            print(f"📍 Start: {clicked_node}")
                        elif event.button == 3:  # Right click
                            self.goal_node = clicked_node
                            print(f"🎯 Destination: {clicked_node}")
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        # Find optimal route
                        self.find_optimal_route()
                    elif event.key == pygame.K_1 and len(self.route_options) >= 1:
                        self.select_route_option(0)
                    elif event.key == pygame.K_2 and len(self.route_options) >= 2:
                        self.select_route_option(1)
                    elif event.key == pygame.K_3 and len(self.route_options) >= 3:
                        self.select_route_option(2)
                    elif event.key == pygame.K_r:
                        self.start_node = None
                        self.goal_node = None
                        self.current_path = None
                        self.route_options = []
                        print("🔄 Navigation reset")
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
        print("👋 Pakistan Smart Navigator closed.")