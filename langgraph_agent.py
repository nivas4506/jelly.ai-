"""
LangGraph Agent - Advanced graph-based AI agent with state management
"""

from typing import TypedDict, Annotated, List, Dict, Any
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from datetime import datetime
import json


class AgentState(TypedDict):
    """State definition for the agent graph"""
    messages: List[Dict[str, str]]
    user_input: str
    agent_response: str
    command_type: str
    tool_results: Dict[str, Any]
    conversation_history: List[Dict[str, str]]
    learning_metrics: Dict[str, Any]
    next_action: str


class LangGraphAgent:
    """Graph-based agent using LangGraph for workflow management"""
    
    def __init__(self, name: str = "jelly"):
        self.name = name
        self.graph = self._build_graph()
        self.training_data = []
        
    def _build_graph(self) -> StateGraph:
        """Build the agent workflow graph"""
        workflow = StateGraph(AgentState)
        
        # Add nodes to the graph
        workflow.add_node("analyze_input", self.analyze_input)
        workflow.add_node("route_command", self.route_command)
        workflow.add_node("execute_tool", self.execute_tool)
        workflow.add_node("generate_response", self.generate_response)
        workflow.add_node("learn_from_interaction", self.learn_from_interaction)
        workflow.add_node("update_metrics", self.update_metrics)
        
        # Define the graph flow
        workflow.set_entry_point("analyze_input")
        
        workflow.add_edge("analyze_input", "route_command")
        
        # Conditional routing based on command type
        workflow.add_conditional_edges(
            "route_command",
            self.should_use_tool,
            {
                "tool": "execute_tool",
                "direct": "generate_response"
            }
        )
        
        workflow.add_edge("execute_tool", "generate_response")
        workflow.add_edge("generate_response", "learn_from_interaction")
        workflow.add_edge("learn_from_interaction", "update_metrics")
        workflow.add_edge("update_metrics", END)
        
        return workflow.compile()
    
    def analyze_input(self, state: AgentState) -> AgentState:
        """Analyze user input and extract intent"""
        user_input = state.get("user_input", "").lower()
        
        # Extract command type
        if "time" in user_input or "date" in user_input:
            command_type = "time"
        elif "calculate" in user_input or "math" in user_input:
            command_type = "calculate"
        elif "search" in user_input:
            command_type = "search"
        elif "note" in user_input or "save" in user_input:
            command_type = "note"
        elif "syntax" in user_input or "code" in user_input:
            command_type = "programming"
        elif "learning" in user_input or "stats" in user_input:
            command_type = "learning"
        elif "help" in user_input:
            command_type = "help"
        else:
            command_type = "general"
        
        state["command_type"] = command_type
        state["messages"] = state.get("messages", []) + [{
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().isoformat()
        }]
        
        return state
    
    def route_command(self, state: AgentState) -> AgentState:
        """Route the command to appropriate handler"""
        command_type = state["command_type"]
        
        # Determine if we need to use tools
        tool_commands = ["time", "calculate", "search", "note", "programming"]
        
        if command_type in tool_commands:
            state["next_action"] = "tool"
        else:
            state["next_action"] = "direct"
        
        return state
    
    def should_use_tool(self, state: AgentState) -> str:
        """Decide whether to use a tool or respond directly"""
        return state.get("next_action", "direct")
    
    def execute_tool(self, state: AgentState) -> AgentState:
        """Execute the appropriate tool based on command type"""
        command_type = state["command_type"]
        user_input = state["user_input"]
        tool_results = {}
        
        if command_type == "time":
            tool_results["result"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            tool_results["type"] = "time"
        
        elif command_type == "calculate":
            # Extract expression
            parts = user_input.split(maxsplit=1)
            if len(parts) > 1:
                try:
                    expression = parts[1]
                    allowed_chars = set("0123456789+-*/()%. ")
                    if all(c in allowed_chars for c in expression):
                        result = eval(expression)
                        tool_results["result"] = f"Result: {result}"
                    else:
                        tool_results["result"] = "Error: Invalid characters"
                except Exception as e:
                    tool_results["result"] = f"Error: {str(e)}"
                tool_results["type"] = "calculation"
        
        elif command_type == "search":
            query = user_input.split("search", 1)[1].strip() if "search" in user_input else ""
            tool_results["result"] = f"[Simulated] Search results for: {query}"
            tool_results["type"] = "search"
        
        elif command_type == "note":
            content = user_input.split("note", 1)[1].strip() if "note" in user_input else ""
            tool_results["result"] = f"Note saved: {content}"
            tool_results["type"] = "note"
        
        elif command_type == "programming":
            tool_results["result"] = "Programming syntax information (using knowledge base)"
            tool_results["type"] = "programming"
        
        state["tool_results"] = tool_results
        return state
    
    def generate_response(self, state: AgentState) -> AgentState:
        """Generate the final response"""
        command_type = state["command_type"]
        tool_results = state.get("tool_results", {})
        
        if tool_results:
            response = tool_results.get("result", "")
        elif command_type == "help":
            response = self._get_help_message()
        elif command_type == "learning":
            response = self._get_learning_stats(state)
        elif command_type == "general":
            response = (
                f"I'm {self.name}, your AI assistant powered by LangGraph! "
                "I use graph-based workflows for intelligent task processing. "
                "Type 'help' for available commands."
            )
        else:
            response = "I'm processing your request..."
        
        state["agent_response"] = response
        state["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now().isoformat()
        })
        
        return state
    
    def learn_from_interaction(self, state: AgentState) -> AgentState:
        """Learn from the interaction for continuous improvement"""
        # Record training data
        training_sample = {
            "input": state["user_input"],
            "command_type": state["command_type"],
            "response": state["agent_response"],
            "timestamp": datetime.now().isoformat(),
            "success": True  # Could be determined by feedback
        }
        
        self.training_data.append(training_sample)
        
        # Update learning metrics
        if "learning_metrics" not in state or state["learning_metrics"] is None:
            state["learning_metrics"] = {
                "total_interactions": 0,
                "command_distribution": {},
                "success_rate": 1.0
            }
        
        metrics = state.get("learning_metrics", {})
        if not isinstance(metrics, dict):
            metrics = {
                "total_interactions": 0,
                "command_distribution": {},
                "success_rate": 1.0
            }
        
        metrics["total_interactions"] = metrics.get("total_interactions", 0) + 1
        
        # Update command distribution
        cmd_type = state.get("command_type", "unknown")
        if "command_distribution" not in metrics:
            metrics["command_distribution"] = {}
        if cmd_type not in metrics["command_distribution"]:
            metrics["command_distribution"][cmd_type] = 0
        metrics["command_distribution"][cmd_type] += 1
        
        state["learning_metrics"] = metrics
        
        return state
    
    def update_metrics(self, state: AgentState) -> AgentState:
        """Update performance metrics"""
        # Save training data periodically
        if len(self.training_data) % 10 == 0:
            self._save_training_data()
        
        return state
    
    def _save_training_data(self):
        """Save training data to file"""
        try:
            with open("training_data.json", "w", encoding="utf-8") as f:
                json.dump(self.training_data, f, indent=2)
        except Exception as e:
            print(f"Error saving training data: {e}")
    
    def _get_help_message(self) -> str:
        """Get help message"""
        return """
🤖 LangGraph Agent - Advanced Graph-Based Assistant
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Features:
  ✓ Graph-based workflow processing
  ✓ State management across conversations
  ✓ Automatic learning from interactions
  ✓ Tool orchestration and routing
  ✓ Performance metrics tracking

Available Commands:
  - 'time' - Get current time
  - 'calculate <expr>' - Perform calculations
  - 'search <query>' - Search (simulated)
  - 'note <content>' - Save notes
  - 'learning stats' - View training metrics
  - 'help' - Show this message
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    def _get_learning_stats(self, state: AgentState) -> str:
        """Get learning statistics"""
        metrics = state.get("learning_metrics", {})
        
        output = "\n🧠 LangGraph Agent Training Statistics\n"
        output += "=" * 60 + "\n"
        output += f"Total Interactions: {metrics.get('total_interactions', 0)}\n"
        output += f"Training Samples: {len(self.training_data)}\n"
        output += f"Success Rate: {metrics.get('success_rate', 1.0)*100:.1f}%\n\n"
        
        cmd_dist = metrics.get('command_distribution', {})
        if cmd_dist:
            output += "Command Distribution:\n"
            for cmd, count in sorted(cmd_dist.items(), key=lambda x: x[1], reverse=True):
                output += f"  • {cmd}: {count} times\n"
        
        output += "=" * 60 + "\n"
        return output
    
    def process(self, user_input: str) -> str:
        """Process user input through the graph"""
        initial_state: AgentState = {
            "messages": [],
            "user_input": user_input,
            "agent_response": "",
            "command_type": "",
            "tool_results": {},
            "conversation_history": [],
            "learning_metrics": getattr(self, 'global_metrics', {}),
            "next_action": ""
        }
        
        # Run through the graph
        result = self.graph.invoke(initial_state)
        
        # Store global metrics
        self.global_metrics = result.get("learning_metrics", {})
        
        return result
    
    def visualize_graph(self, output_file: str = "agent_graph.png"):
        """Visualize the agent's graph structure"""
        try:
            from IPython.display import Image, display
            display(Image(self.graph.get_graph().draw_mermaid_png()))
        except ImportError:
            print("Graph visualization requires IPython and mermaid dependencies")
            print("\nGraph Structure (Text):")
            print("analyze_input -> route_command -> [execute_tool OR generate_response]")
            print("-> generate_response -> learn_from_interaction -> update_metrics -> END")


def main():
    """Demo the LangGraph agent"""
    agent = LangGraphAgent(name="jelly")
    
    print("\n" + "="*60)
    print("  LangGraph AI Agent - Graph-Based Workflow")
    print("="*60)
    print("Type 'exit' to quit\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["exit", "quit", "bye"]:
                print(f"\n{agent.name}: Goodbye!")
                break
            
            response = agent.process(user_input)
            print(f"\n{agent.name}: {response}\n")
            
        except KeyboardInterrupt:
            print(f"\n\n{agent.name}: Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}\n")


if __name__ == "__main__":
    main()
