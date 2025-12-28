# AI Agent

A simple yet powerful AI agent built with Python that can process commands, maintain conversation context, and execute various tools/actions.

## Features

✨ **Core Capabilities**
- Interactive conversational interface
- Command processing and routing
- Conversation history tracking
- Tool/action execution system
- Extensible architecture

🛠️ **Built-in Tools**
- **Time & Date**: Get current date and time
- **Calculator**: Perform mathematical calculations
- **Web Search**: Search capabilities (simulated, ready for API integration)
- **Note Taking**: Save notes to files
- **History**: View conversation history

## Quick Start

### 1. Installation

No external dependencies required for basic functionality!

```bash
# Navigate to the project directory
cd "c:\Users\A\ai agents"

# (Optional) Install additional packages
pip install -r requirements.txt
```

### 2. Run the Agent

```bash
python agent.py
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

## Project Structure

```
ai agents/
├── agent.py           # Main AI agent implementation
├── config.py          # Configuration settings
├── requirements.txt   # Python dependencies
├── README.md          # This file
└── notes.txt          # Saved notes (created on first use)
```

## Customization

### Adding New Tools

To add a new tool/capability to the agent:

1. **Add the tool method** to the `AIAgent` class:
```python
def my_new_tool(self, param: str) -> str:
    """Description of what the tool does"""
    # Your implementation
    return "Tool result"
```

2. **Register the tool** in `_initialize_tools()`:
```python
def _initialize_tools(self) -> Dict[str, callable]:
    return {
        # ... existing tools
        "my_new_tool": self.my_new_tool,
    }
```

3. **Add command routing** in `process_command()`:
```python
elif "mytool" in user_input:
    response = self.my_new_tool(user_input)
```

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

## Integration with LLMs

To integrate with actual LLM APIs, uncomment the relevant packages in [requirements.txt](requirements.txt) and modify the agent to call the API:

### OpenAI Example
```python
import openai

def generate_response(self, user_input: str) -> str:
    response = openai.ChatCompletion.create(
        model=self.model,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content
```

### Anthropic Example
```python
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def generate_response(self, user_input: str) -> str:
    message = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
    return message.content[0].text
```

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
- [AutoGen](https://microsoft.github.io/autogen/) - Multi-agent framework

---

**Happy Building! 🚀**
