import pygame
import math
import json
import os
import sys

# Add parent directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from graph import Graph
from algorithms.dijkstra import dijkstra_shortest_path

class RealMapNavigator:
    def __init__(self, width=1200, height=800):
        self.width = width
        self.height = height
        
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("🗺️ Pakistan Real-Time Navigator")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 18)
        self.title_font = pygame.font.SysFont('Arial', 24, bold=True)
        
        self.graph = Graph()
        self.locations = {}
        self.node_positions = {}
        
        # Navigation state
        self.start_location = None
        self.destination = None
        self.current_route = None
        self.alternate_routes = []
        self.selected_route_index = 0
        
        # Load real data
        self.load_pakistan_data()
        
        print("✅ Real Pakistan Map Navigator Ready!")
    
    def load_pakistan_data(self):
        """Load real Pakistani location data"""
        try:
            data_file = os.path.join('data', 'pakistan_locations.json')
            with open(data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            print("📁 Loading Pakistan location data...")
            
            # Convert coordinates to screen positions
            all_locations = []
            for category in ['universities', 'landmarks', 'commercial', 'residential']:
                all_locations.extend(data['islamabad_rawalpindi'].get(category, []))
            
            # Find bounds for mapping
            lats = [loc['coordinates'][0] for loc in all_locations]
            lons = [loc['coordinates'][1] for loc in all_locations]
            min_lat, max_lat = min(lats), max(lats)
            min_lon, max_lon = min(lons), max(lons)
            
            # Map to screen coordinates
            for category in ['universities', 'landmarks', 'commercial', 'residential']:
                for location in data['islamabad_rawalpindi'].get(category, []):
                    loc_id = location['id']
                    lat, lon = location['coordinates']
                    
                    # Convert to screen coordinates (inverted Y for proper display)
                    x = int((lon - min_lon) / (max_lon - min_lon) * (self.width - 200)) + 100
                    y = self.height - int((lat - min_lat) / (max_lat - min_lat) * (self.height - 200)) - 100
                    
                    self.locations[loc_id] = location
                    self.node_positions[loc_id] = (x, y)
                    self.graph.add_node(loc_id)
                    print(f"   📍 Added: {location['name']}")
            
            # Add roads
            for road in data['roads']:
                self.graph.add_edge(road['from'], road['to'], road['base_time'])
                print(f"   🛣️  Road: {road['from']} → {road['to']} ({road['base_time']}min)")
            
            print(f"✅ Successfully loaded {len(self.locations)} locations and {len(data['roads'])} roads")
            
        except Exception as e:
            print(f"❌ Error loading JSON data: {e}")
            print("🔄 Using fallback data instead...")
            self.load_fallback_data()
    
    def load_fallback_data(self):
        """Fallback data if JSON fails"""
        print("📁 Loading fallback data...")
        
        fallback_locations = {
            'riphah': {'name': 'Riphah International University', 'type': 'university'},
            'nust': {'name': 'NUST University', 'type': 'university'}, 
            'faisal': {'name': 'Faisal Mosque', 'type': 'landmark'},
            'centaurus': {'name': 'Centaurus Mall', 'type': 'landmark'},
            'saddar': {'name': 'Rawalpindi Saddar', 'type': 'commercial'},
            'bahria': {'name': 'Bahria Town', 'type': 'residential'},
            'quaid': {'name': 'Quaid-e-Azam University', 'type': 'university'},
            'air': {'name': 'Air University', 'type': 'university'},
            'airport': {'name': 'Islamabad Airport', 'type': 'transport'},
            'monument': {'name': 'Pakistan Monument', 'type': 'landmark'},
            'blue_area': {'name': 'Blue Area', 'type': 'commercial'},
            'dha2': {'name': 'DHA Phase 2', 'type': 'residential'},
            'e7': {'name': 'Sector E-7', 'type': 'residential'},
            'jinnah': {'name': 'Jinnah Super Market', 'type': 'commercial'}
        }
        
        positions = {
            'riphah': (300, 400),
            'nust': (700, 350),
            'faisal': (400, 250),
            'centaurus': (600, 300),
            'saddar': (200, 500),
            'bahria': (800, 550),
            'quaid': (500, 200),
            'air': (550, 280),
            'airport': (750, 300),
            'monument': (350, 320),
            'blue_area': (650, 250),
            'dha2': (250, 450),
            'e7': (450, 350),
            'jinnah': (580, 200)
        }
        
        # ENHANCED: More connections including direct Riphah-NUST
        roads = [
            ('riphah', 'nust', 25),      # Direct connection
            ('riphah', 'faisal', 15),
            ('riphah', 'centaurus', 12),
            ('riphah', 'monument', 6),
            ('riphah', 'saddar', 18),
            ('nust', 'centaurus', 18),
            ('nust', 'airport', 20),
            ('nust', 'bahria', 30),
            ('faisal', 'centaurus', 8),
            ('faisal', 'quaid', 5),
            ('centaurus', 'bahria', 25),
            ('centaurus', 'blue_area', 5),
            ('centaurus', 'air', 10),
            ('saddar', 'dha2', 10),
            ('air', 'quaid', 18),
            ('monument', 'faisal', 4)
        ]
        
        for loc_id, info in fallback_locations.items():
            self.locations[loc_id] = info
            self.node_positions[loc_id] = positions[loc_id]
            self.graph.add_node(loc_id)
        
        for road in roads:
            self.graph.add_edge(road[0], road[1], road[2])
        
        print("✅ Loaded fallback data with enhanced connections")
    
    def find_all_routes(self):
        """Find multiple route options between start and destination"""
        if not self.start_location or not self.destination:
            print("❌ Please select both start and destination!")
            return []
        
        self.alternate_routes = []
        
        print(f"🔍 Finding routes: {self.start_location} → {self.destination}")
        
        # Method 1: Fastest route (current traffic)
        fastest_path, fastest_time, _ = dijkstra_shortest_path(self.graph, self.start_location, self.destination)
        
        # FIX: Check if path exists before processing
        if fastest_path is None:
            print("❌ No route found between selected locations!")
            return []
        
        print(f"✅ Found fastest route with {len(fastest_path)} points")
        
        # Add the fastest route
        self.alternate_routes.append({
            'type': '🚀 FASTEST ROUTE',
            'path': fastest_path,
            'time': fastest_time,
            'distance': self.calculate_route_distance(fastest_path),
            'savings': self.calculate_time_savings(fastest_time)
        })
        
        # Method 2: Alternative route (different path) - only if we have enough points
        if len(fastest_path) > 2:
            print("🔍 Looking for alternative routes...")
            alternative_found = False
            
            for i in range(len(fastest_path) - 1):
                temp_graph = Graph()
                
                # Copy all nodes
                for node in self.graph.get_nodes():
                    temp_graph.add_node(node)
                
                # Copy all edges except the current segment
                for node, neighbors in self.graph.adjacency_list.items():
                    for neighbor, weight in neighbors.items():
                        if (node == fastest_path[i] and neighbor == fastest_path[i+1]) or \
                           (node == fastest_path[i+1] and neighbor == fastest_path[i]):
                            continue  # Skip this edge
                        temp_graph.add_edge(node, neighbor, weight)
                
                # Find alternative path
                alt_path, alt_time, _ = dijkstra_shortest_path(temp_graph, self.start_location, self.destination)
                
                # FIX: Check if alternative path exists and is different
                if alt_path and alt_path != fastest_path:
                    self.alternate_routes.append({
                        'type': '🔄 ALTERNATE ROUTE',
                        'path': alt_path,
                        'time': alt_time,
                        'distance': self.calculate_route_distance(alt_path),
                        'savings': self.calculate_time_savings(alt_time)
                    })
                    alternative_found = True
                    print(f"✅ Found alternate route: {alt_time} minutes")
                    break
            
            if not alternative_found:
                print("ℹ️  No alternative routes found")
        
        # Method 3: Add a scenic route (simulated)
        if len(self.alternate_routes) > 0:
            base_route = self.alternate_routes[0]
            scenic_time = int(base_route['time'] * 1.3)  # 30% longer
            scenic_distance = base_route['distance'] * 1.4
            
            self.alternate_routes.append({
                'type': '🌄 SCENIC ROUTE',
                'path': base_route['path'],  # Same path, different time
                'time': scenic_time,
                'distance': scenic_distance,
                'savings': self.calculate_time_savings(scenic_time)
            })
            print(f"✅ Added scenic route option: {scenic_time} minutes")
        
        print(f"🎯 Total routes found: {len(self.alternate_routes)}")
        return self.alternate_routes
    
    def calculate_route_distance(self, path):
        """Calculate total distance of route (simulated)"""
        if not path or len(path) < 2:
            return 0
        # Simulated distance: ~2km per segment
        return (len(path) - 1) * 2.5
    
    def calculate_time_savings(self, time):
        """Calculate time savings compared to average"""
        # Simple simulation - assume this route is faster than average
        average_time = time * 1.2  # Assume 20% faster than average
        return max(0, int(average_time - time))
    
    def draw_map(self):
        """Draw the real map interface"""
        self.screen.fill((240, 248, 255))  # Light blue background
        
        # Draw roads
        for node, neighbors in self.graph.adjacency_list.items():
            for neighbor, weight in neighbors.items():
                if node in self.node_positions and neighbor in self.node_positions:
                    start_pos = self.node_positions[node]
                    end_pos = self.node_positions[neighbor]
                    
                    # Road style based on type
                    road_color = (100, 100, 100)
                    road_width = 3
                    
                    # Highlight current route
                    if self.current_route and node in self.current_route and neighbor in self.current_route:
                        if abs(self.current_route.index(node) - self.current_route.index(neighbor)) == 1:
                            road_color = (0, 100, 255)
                            road_width = 5
                    
                    pygame.draw.line(self.screen, road_color, start_pos, end_pos, road_width)
        
        # Draw locations
        for loc_id, pos in self.node_positions.items():
            location = self.locations[loc_id]
            
            # Determine color by type
            if location['type'] == 'university':
                color = (0, 128, 0)  # Green
                size = 25
            elif location['type'] == 'landmark':
                color = (255, 165, 0)  # Orange
                size = 22
            elif location['type'] == 'commercial':
                color = (128, 0, 128)  # Purple
                size = 20
            elif location['type'] == 'transport':
                color = (139, 0, 0)  # Dark red
                size = 22
            else:
                color = (70, 130, 180)  # Steel blue
                size = 18
            
            # Highlight selected locations
            if loc_id == self.start_location:
                color = (0, 255, 0)  # Bright green
                size = 30
            elif loc_id == self.destination:
                color = (255, 0, 0)  # Bright red
                size = 30
            
            # Draw location marker
            pygame.draw.circle(self.screen, color, pos, size)
            pygame.draw.circle(self.screen, (0, 0, 0), pos, size, 2)
            
            # Draw location name
            name = location['name'].split()[0]  # First word only
            text = self.font.render(name, True, (0, 0, 0))
            text_rect = text.get_rect(center=(pos[0], pos[1] + size + 10))
            self.screen.blit(text, text_rect)
        
        # Draw info panel
        self.draw_info_panel()
    
    def draw_info_panel(self):
        """Draw navigation information panel"""
        # Side panel background
        pygame.draw.rect(self.screen, (255, 255, 255), (self.width - 350, 0, 350, self.height))
        pygame.draw.rect(self.screen, (200, 200, 200), (self.width - 350, 0, 2, self.height))
        
        # Title
        title = self.title_font.render("🇵🇰 Pakistan Navigator", True, (0, 0, 128))
        self.screen.blit(title, (self.width - 330, 20))
        
        # Current selection
        start_name = self.locations[self.start_location]['name'] if self.start_location else "Not selected"
        dest_name = self.locations[self.destination]['name'] if self.destination else "Not selected"
        
        start_text = self.font.render(f"📍 FROM: {start_name}", True, (0, 128, 0))
        dest_text = self.font.render(f"🎯 TO: {dest_name}", True, (255, 0, 0))
        
        self.screen.blit(start_text, (self.width - 330, 70))
        self.screen.blit(dest_text, (self.width - 330, 100))
        
        # Route information
        if self.current_route and self.alternate_routes:
            current_route = self.alternate_routes[self.selected_route_index]
            
            route_title = self.font.render(f"🛣️ {current_route['type']}", True, (0, 0, 255))
            self.screen.blit(route_title, (self.width - 330, 140))
            
            # Route details
            time_text = self.font.render(f"⏱️ Travel Time: {current_route['time']} min", True, (0, 0, 0))
            dist_text = self.font.render(f"📏 Distance: {current_route['distance']:.1f} km", True, (0, 0, 0))
            save_text = self.font.render(f"💰 Time Saving: {current_route['savings']} min", True, (0, 128, 0))
            
            self.screen.blit(time_text, (self.width - 330, 170))
            self.screen.blit(dist_text, (self.width - 330, 195))
            self.screen.blit(save_text, (self.width - 330, 220))
            
            # Route steps
            steps_text = self.font.render("📍 Route Steps:", True, (0, 0, 0))
            self.screen.blit(steps_text, (self.width - 330, 250))
            
            for i, step in enumerate(current_route['path']):
                step_name = self.locations[step]['name'].split()[0]
                step_text = self.font.render(f"  {i+1}. {step_name}", True, (100, 100, 100))
                self.screen.blit(step_text, (self.width - 330, 275 + i * 20))
                if i >= 5:  # Limit display to 6 steps
                    more_text = self.font.render(f"  ... and {len(current_route['path']) - 6} more", True, (100, 100, 100))
                    self.screen.blit(more_text, (self.width - 330, 275 + (i+1) * 20))
                    break
        
        # Multiple routes
        if len(self.alternate_routes) > 1:
            routes_text = self.font.render("🔄 Available Routes:", True, (0, 0, 0))
            self.screen.blit(routes_text, (self.width - 330, 400))
            
            for i, route in enumerate(self.alternate_routes):
                color = (0, 0, 255) if i == self.selected_route_index else (100, 100, 100)
                route_option = self.font.render(f"{i+1}. {route['type']} - {route['time']}min", True, color)
                self.screen.blit(route_option, (self.width - 330, 425 + i * 25))
        
        # Instructions
        instructions = [
            "🎮 CONTROLS:",
            "• Click locations to select",
            "• SPACE: Find routes", 
            "• 1-9: Select route option",
            "• R: Reset   ESC: Quit"
        ]
        
        for i, instruction in enumerate(instructions):
            inst_text = self.font.render(instruction, True, (0, 0, 0))
            self.screen.blit(inst_text, (self.width - 330, self.height - 150 + i * 25))
    
    def find_node_at_position(self, pos):
        """Find which location is clicked"""
        for loc_id, node_pos in self.node_positions.items():
            distance = math.sqrt((pos[0] - node_pos[0])**2 + (pos[1] - node_pos[1])**2)
            if distance <= 30:  # Clickable area
                return loc_id
        return None
    
    def run(self):
        """Main navigation loop"""
        running = True
        print("🗺️ Real Pakistan Navigator Started!")
        print("💡 Click any two locations and press SPACE for navigation!")
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        clicked_loc = self.find_node_at_position(event.pos)
                        if clicked_loc:
                            if not self.start_location:
                                self.start_location = clicked_loc
                                print(f"📍 Start: {self.locations[clicked_loc]['name']}")
                            elif not self.destination:
                                self.destination = clicked_loc
                                print(f"🎯 Destination: {self.locations[clicked_loc]['name']}")
                            else:
                                # Reset and select new start
                                self.start_location = clicked_loc
                                self.destination = None
                                self.current_route = None
                                self.alternate_routes = []
                                print(f"📍 New Start: {self.locations[clicked_loc]['name']}")
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and self.start_location and self.destination:
                        routes = self.find_all_routes()
                        if routes:
                            self.current_route = routes[0]['path']
                            self.selected_route_index = 0
                            print(f"✅ Success! Found {len(routes)} route options")
                        else:
                            print("❌ No routes found between these locations!")
                    
                    elif event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5]:
                        index = event.key - pygame.K_1
                        if index < len(self.alternate_routes):
                            self.selected_route_index = index
                            self.current_route = self.alternate_routes[index]['path']
                            print(f"🔄 Selected: {self.alternate_routes[index]['type']}")
                    
                    elif event.key == pygame.K_r:
                        self.start_location = None
                        self.destination = None
                        self.current_route = None
                        self.alternate_routes = []
                        print("🔄 Navigation reset")
                    
                    elif event.key == pygame.K_ESCAPE:
                        running = False
            
            self.draw_map()
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        print("👋 Pakistan Navigator closed.")