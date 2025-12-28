from langgraph import LangGraph
from tools import ToolManager
from rag_system import RAGSystem

class JellyAIAgent:
    def __init__(self):
        self.lang_graph = LangGraph()
        self.tool_manager = ToolManager()
        self.rag_system = RAGSystem()

    def process_input(self, user_input):
        # Process user input and determine the action
        response = self.lang_graph.process(user_input)
        return response

    def execute_tool(self, tool_name, parameters):
        # Execute a tool based on the user's request
        result = self.tool_manager.execute(tool_name, parameters)
        return result

    def retrieve_knowledge(self, query):
        # Use the RAG system to retrieve relevant knowledge
        knowledge = self.rag_system.retrieve(query)
        return knowledge

    def run(self):
        # Main loop for the agent
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                print("Exiting Jelly AI Agent.")
                break
            
            response = self.process_input(user_input)
            print(f"Jelly AI: {response}")

            # Additional logic for tool execution or knowledge retrieval can be added here

if __name__ == "__main__":
    agent = JellyAIAgent()
    agent.run()