class Graph:
    """
    Graph implementation using Adjacency List
    Supports both weighted and unweighted graphs
    """
    
    def __init__(self, directed=False):
        self.adjacency_list = {}
        self.directed = directed
        self.nodes = set()
    
    def add_node(self, node):
        """Add a node to the graph"""
        if node not in self.adjacency_list:
            self.adjacency_list[node] = {}
            self.nodes.add(node)
    
    def add_edge(self, node1, node2, weight=1):
        """
        Add an edge between node1 and node2
        For unweighted graphs, default weight is 1
        """
        self.add_node(node1)
        self.add_node(node2)
        
        self.adjacency_list[node1][node2] = weight
        
        if not self.directed:
            self.adjacency_list[node2][node1] = weight
    
    def get_neighbors(self, node):
        """Get all neighbors of a node"""
        return self.adjacency_list.get(node, {})
    
    def get_nodes(self):
        """Get all nodes in the graph"""
        return list(self.nodes)
    
    def get_edges(self):
        """Get all edges in the graph"""
        edges = []
        for node, neighbors in self.adjacency_list.items():
            for neighbor, weight in neighbors.items():
                edges.append((node, neighbor, weight))
        return edges
    
    def __str__(self):
        """String representation of the graph"""
        result = []
        for node, neighbors in self.adjacency_list.items():
            if neighbors:
                neighbors_str = ", ".join([f"{n}({w})" for n, w in neighbors.items()])
                result.append(f"{node} -> [{neighbors_str}]")
            else:
                result.append(f"{node} -> []")
        return "\n".join(result)