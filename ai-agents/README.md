# AI Agent with LangGraph Integration

A simple yet powerful AI agent built with Python that can process commands, maintain conversation context, and execute various tools/actions. This version includes integration with LangGraph for enhanced graph-based functionalities.

## Features

✨ **Core Capabilities**
- Interactive conversational interface
- Command processing and routing
- Conversation history tracking
- Tool/action execution system
- Extensible architecture
- **LangGraph Integration**: Enhanced graph management and node interactions

🛠️ **Built-in Tools**
- **Time & Date**: Get current date and time
- **Calculator**: Perform mathematical calculations
- **Web Search**: Search capabilities (simulated, ready for API integration)
- **Note Taking**: Save notes to files
- **History**: View conversation history

## Quick Start

### 1. Installation

No external dependencies required for basic functionality! Ensure you have LangGraph installed for graph features.

```bash
# Navigate to the project directory
cd "c:\Users\A\ai agents"

# Install required packages
pip install -r requirements.txt
```

### 2. Run the Agent

```bash
python src/agent.py
```

### 3. Start Interacting

```
You: help

AI Assistant: 
Available Commands:
- 'time' or 'date' - Get current date and time
- 'calculate <expression>' - Perform mathematical calculations
- 'search <query>' - Search the web (simulated)
- 'note <content>' - Save a note
- 'history' - View conversation history
- 'graph <command>' - Interact with the graph (e.g., add node)
- 'help' - Show this help message
- 'exit', 'quit', or 'bye' - Exit the agent
```

## Usage Examples

### Get Current Time
```
You: what time is it?
AI Assistant: Current time: 2025-12-28 14:30:45
```

### Perform Calculations
```
You: calculate 125 * 8
AI Assistant: Result: 1000
```

### Save Notes
```
You: note Buy groceries tomorrow
AI Assistant: Note saved to notes.txt
```

### Search (Simulated)
```
You: search Python tutorials
AI Assistant: [Simulated] Search results for: Python tutorials
- Result 1
- Result 2
- Result 3
```

### View History
```
You: history
AI Assistant: Conversation History:
--------------------------------------------------
USER: what time is it?
ASSISTANT: Current time: 2025-12-28 14:30:45
...
```

### Graph Interaction
```
You: graph add node "Start"
AI Assistant: Node "Start" added to the graph.
```

## Project Structure

```
ai-agents/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── agent.py              # Main AI agent implementation
│   ├── graph/
│   │   ├── __init__.py       # Graph package initialization
│   │   ├── agent_graph.py     # Graph structure and management
│   │   ├── nodes.py           # Node definitions
│   │   └── state.py           # Graph state management
│   ├── tools/
│   │   ├── __init__.py       # Tools package initialization
│   │   ├── calculator.py      # Calculator tool
│   │   ├── time_tool.py       # Time tool
│   │   ├── web_search.py      # Web search tool
│   │   └── note_taking.py     # Note-taking tool
│   └── utils/
│       ├── __init__.py       # Utils package initialization
│       └── helpers.py         # Helper functions
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── notes.txt                  # Saved notes
└── README.md                  # This file
```

## Customization

### Adding New Tools

To add a new tool/capability to the agent:

1. **Add the tool method** to the `AIAgent` class.
2. **Register the tool** in `_initialize_tools()`.
3. **Add command routing** in `process_command()`.

### Configuration

Edit [config.py](config.py) to customize:
- Agent name and model
- API keys (for external services)
- File paths
- Feature toggles

### Environment Variables

For secure API key storage, use environment variables:

```bash
# Windows PowerShell
$env:OPENAI_API_KEY="your-api-key-here"

# Or create a .env file
OPENAI_API_KEY=your-api-key-here
ANTHROPIC_API_KEY=your-api-key-here
```

## Advanced Features (Coming Soon)

- 🔌 LLM API integration (OpenAI, Anthropic, etc.)
- 🌐 Real web search capabilities
- 💾 Persistent conversation storage
- 🎨 Rich terminal UI with colors
- 🔧 Plugin system for custom tools
- 📊 Analytics and logging

## Integration with LangGraph

To integrate with LangGraph, ensure you have the necessary imports and configurations in your agent and graph files. Refer to the LangGraph documentation for specific usage patterns.

## Troubleshooting

**Issue**: Module not found errors
```bash
# Solution: Install required packages
pip install -r requirements.txt
```

**Issue**: Permission denied when saving notes
```bash
# Solution: Ensure you have write permissions in the directory
```

## Contributing

Feel free to extend this agent with:
- New tools and capabilities
- Better command parsing (NLP, regex)
- External API integrations
- Database storage for history
- Multi-agent systems

## License

This project is open source and available for personal and educational use.

## Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Anthropic Claude API](https://docs.anthropic.com/)
- [LangChain](https://python.langchain.com/) - Framework for LLM applications
- [LangGraph](https://langgraph.com/) - Graph-based framework for AI applications
- [AutoGen](https://microsoft.github.io/autogen/) - Multi-agent framework

---

**Happy Building! 🚀**