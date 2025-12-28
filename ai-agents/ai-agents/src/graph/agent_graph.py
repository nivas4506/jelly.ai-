class AgentGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = {}

    def add_node(self, node_id, node_data):
        """Add a node to the graph."""
        self.nodes[node_id] = node_data
        self.edges[node_id] = []

    def add_edge(self, from_node, to_node):
        """Add a directed edge between two nodes."""
        if from_node in self.nodes and to_node in self.nodes:
            self.edges[from_node].append(to_node)

    def get_neighbors(self, node_id):
        """Get the neighbors of a given node."""
        return self.edges.get(node_id, [])

    def __repr__(self):
        return f"AgentGraph(nodes={self.nodes}, edges={self.edges})"