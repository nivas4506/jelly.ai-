from typing import Dict, Any
from tools.calculator import Calculator
from tools.time_tool import TimeTool
from tools.web_search import WebSearch
from tools.note_taking import NoteTaking
from graph.agent_graph import AgentGraph

class AIAgent:
    def __init__(self):
        self.tools = self._initialize_tools()
        self.graph = AgentGraph()
        self.conversation_history = []

    def _initialize_tools(self) -> Dict[str, Any]:
        return {
            "calculator": Calculator(),
            "time": TimeTool(),
            "web_search": WebSearch(),
            "note_taking": NoteTaking(),
        }

    def process_command(self, user_input: str) -> str:
        self.conversation_history.append(f"USER: {user_input}")
        response = ""

        if "calculate" in user_input:
            expression = user_input.replace("calculate", "").strip()
            response = self.tools["calculator"].calculate(expression)
        elif "time" in user_input or "date" in user_input:
            response = self.tools["time"].get_current_time()
        elif "search" in user_input:
            query = user_input.replace("search", "").strip()
            response = self.tools["web_search"].search(query)
        elif "note" in user_input:
            content = user_input.replace("note", "").strip()
            response = self.tools["note_taking"].save(content)
        elif "history" in user_input:
            response = self.view_history()
        elif "help" in user_input:
            response = self.show_help()
        elif "exit" in user_input or "quit" in user_input or "bye" in user_input:
            response = "Goodbye!"
        else:
            response = "I'm sorry, I didn't understand that."

        self.conversation_history.append(f"ASSISTANT: {response}")
        return response

    def view_history(self) -> str:
        return "\n".join(self.conversation_history)

    def show_help(self) -> str:
        return (
            "Available Commands:\n"
            "- 'time' or 'date' - Get current date and time\n"
            "- 'calculate <expression>' - Perform mathematical calculations\n"
            "- 'search <query>' - Search the web (simulated)\n"
            "- 'note <content>' - Save a note\n"
            "- 'history' - View conversation history\n"
            "- 'help' - Show this help message\n"
            "- 'exit', 'quit', or 'bye' - Exit the agent"
        )

    def run(self):
        while True:
            user_input = input("You: ")
            response = self.process_command(user_input)
            print(f"AI Assistant: {response}")

if __name__ == "__main__":
    agent = AIAgent()
    agent.run()