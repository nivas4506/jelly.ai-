from langgraph import LangGraph

class WebSearchTool:
    def __init__(self):
        self.graph = LangGraph()

    def search(self, query: str) -> str:
        # Simulated search logic using LangGraph
        results = self.graph.query(query)
        return self.format_results(results)

    def format_results(self, results) -> str:
        if not results:
            return "No results found."
        formatted_results = "\n- ".join(results)
        return f"Search results:\n- {formatted_results}"