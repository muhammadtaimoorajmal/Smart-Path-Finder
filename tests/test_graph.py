from src.graph import Graph

# Test the graph implementation
def test_graph():
    g = Graph()
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'C', 1)
    g.add_edge('B', 'D', 5)
    g.add_edge('C', 'D', 8)
    
    print("Graph Structure:")
    print(g)
    print("\nNodes:", g.get_nodes())
    print("Edges:", g.get_edges())
    print("Neighbors of B:", g.get_neighbors('B'))

if __name__ == "__main__":
    test_graph()