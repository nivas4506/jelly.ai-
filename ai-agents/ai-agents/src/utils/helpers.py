def add_langgraph_integration(graph_data):
    """Integrates LangGraph with the existing graph data."""
    from langgraph import LangGraph

    # Initialize LangGraph with the provided graph data
    lang_graph = LangGraph(graph_data)

    return lang_graph

def process_graph_commands(command, lang_graph):
    """Processes commands related to the graph using LangGraph."""
    if command.startswith("add_node"):
        _, node_data = command.split(" ", 1)
        lang_graph.add_node(node_data)
        return f"Node '{node_data}' added to the graph."
    
    elif command.startswith("remove_node"):
        _, node_id = command.split(" ", 1)
        lang_graph.remove_node(node_id)
        return f"Node '{node_id}' removed from the graph."
    
    elif command == "get_graph":
        return lang_graph.get_graph_data()
    
    return "Unknown command."

def visualize_graph(lang_graph):
    """Generates a visualization of the current graph."""
    return lang_graph.visualize()