"""
AI Agent - A conversational AI agent with tool-calling capabilities
"""

import os
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from programming_knowledge import programming_kb
from learning_system import learning_system
from rag_system import rag_system, search_knowledge, add_knowledge, get_rag_stats, list_knowledge


class AIAgent:
    """Main AI Agent class that processes user inputs and executes actions"""
    
    def __init__(self, name: str = "Assistant", model: str = "gpt-4"):
        self.name = name
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        self.tools = self._initialize_tools()
        
    def _initialize_tools(self) -> Dict[str, callable]:
        """Initialize available tools/functions the agent can use"""
        return {
            "get_current_time": self.get_current_time,
            "calculate": self.calculate,
            "search_web": self.search_web,
            "save_note": self.save_note,
            "get_language_syntax": self.get_language_syntax,
            "list_programming_languages": self.list_programming_languages,
            "find_language_by_use_case": self.find_language_by_use_case,
            "get_learning_stats": learning_system.get_learning_stats,
            "learn_command": learning_system.learn_custom_command,
            "search_knowledge": lambda q: search_knowledge(q),
            "add_knowledge": lambda c, m=None: add_knowledge(c, m),
            "rag_stats": lambda: get_rag_stats(),
            "list_knowledge": lambda: list_knowledge(),
        }
    
    def get_current_time(self) -> str:
        """Get the current date and time"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def calculate(self, expression: str) -> str:
        """Safely evaluate a mathematical expression"""
        try:
            # Safe evaluation - only allows basic math operations
            allowed_chars = set("0123456789+-*/()%. ")
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f"Result: {result}"
            else:
                return "Error: Invalid characters in expression"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def search_web(self, query: str) -> str:
        """Simulate web search (placeholder for actual implementation)"""
        return f"[Simulated] Search results for: {query}\n- Result 1\n- Result 2\n- Result 3"
    
    def save_note(self, content: str, filename: str = "notes.txt") -> str:
        """Save a note to a file"""
        try:
            with open(filename, "a", encoding="utf-8") as f:
                timestamp = self.get_current_time()
                f.write(f"\n[{timestamp}]\n{content}\n")
            return f"Note saved to {filename}"
        except Exception as e:
            return f"Error saving note: {str(e)}"
    
    def get_language_syntax(self, language: str) -> str:
        """Get syntax guide for a programming language"""
        return programming_kb.format_language_info(language)
    
    def list_programming_languages(self) -> str:
        """List all available programming languages"""
        langs = programming_kb.list_languages()
        return "Available Programming Languages:\n" + "\n".join([f"  • {lang}" for lang in langs])
    
    def find_language_by_use_case(self, use_case: str) -> str:
        """Find programming languages suitable for a specific use case"""
        langs = programming_kb.search_by_use_case(use_case)
        if langs:
            return f"Languages for '{use_case}':\n" + "\n".join([f"  • {lang}" for lang in langs])
        else:
            return f"No languages found for use case: {use_case}"
    
    def add_message(self, role: str, content: str):
        """Add a message to conversation history"""
        self.conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
    
    def process_command(self, user_input: str) -> str:
        """Process user input and return appropriate response"""
        original_input = user_input
        user_input = user_input.strip().lower()
        
        # Add to conversation history
        self.add_message("user", user_input)
        
        # Check for custom learned commands first
        custom_response = learning_system.get_custom_response(user_input)
        if custom_response:
            learning_system.record_interaction(user_input, custom_response)
            self.add_message("assistant", custom_response)
            return custom_response
        
        # Simple command routing
        if "time" in user_input or "date" in user_input:
            response = f"Current time: {self.get_current_time()}"
        
        elif "calculate" in user_input or "math" in user_input:
            parts = user_input.split(maxsplit=1)
            if len(parts) > 1:
                response = self.calculate(parts[1])
            else:
                response = "Please provide a mathematical expression to calculate."
        
        elif "search" in user_input:
            parts = user_input.split("search", 1)
            if len(parts) > 1:
                query = parts[1].strip()
                response = self.search_web(query)
            else:
                response = "Please provide a search query."
        
        elif "note" in user_input or "save" in user_input:
            for keyword in ["note", "save"]:
                if keyword in user_input:
                    parts = user_input.split(keyword, 1)
                    if len(parts) > 1:
                        content = parts[1].strip()
                        response = self.save_note(content)
                        break
            else:
                response = "Please provide content to save."
        
        elif "learning" in user_input or "stats" in user_input or "training" in user_input:
            if "reset" in user_input:
                response = learning_system.reset_learning()
            else:
                response = learning_system.get_learning_stats() + "\n" + learning_system.suggest_improvements()
        
        elif "learn" in user_input and "command" in user_input:
            try:
                parts = user_input.split(":", 1)[1].split("->")
                if len(parts) == 2:
                    trigger = parts[0].strip()
                    resp = parts[1].strip()
                    response = learning_system.learn_custom_command(trigger, resp)
                else:
                    response = "Format: 'learn command: trigger -> response'"
            except:
                response = "Format: 'learn command: trigger -> response'\nExample: 'learn command: hello -> Hi there!'"
        
        elif "set preference" in user_input:
            try:
                parts = user_input.split(":", 1)[1].split("=")
                if len(parts) == 2:
                    key = parts[0].strip()
                    value = parts[1].strip()
                    learning_system.set_preference(key, value)
                    response = f"Preference set: {key} = {value}"
                else:
                    response = "Format: 'set preference: key = value'"
            except:
                response = "Format: 'set preference: key = value'\nExample: 'set preference: language = Python'"
        
        elif "export knowledge" in user_input:
            response = learning_system.export_knowledge()
        
        elif "import knowledge" in user_input:
            words = user_input.split()
            filename = "knowledge_export.json"
            if len(words) > 2:
                filename = words[-1]
            response = learning_system.import_knowledge(filename)
        
        elif "help" in user_input:
            response = self.get_help()
        
        elif "history" in user_input:
            response = self.get_conversation_history()
        
        elif "languages" in user_input or ("list" in user_input and "programming" in user_input):
            response = self.list_programming_languages()
        
        elif "syntax" in user_input or "code" in user_input or "example" in user_input:
            for lang in ["python", "javascript", "java", "cpp", "c++", "csharp", "c#", 
                        "typescript", "php", "go", "golang", "rust", "swift", "kotlin",
                        "ruby", "r", "scala", "perl", "dart", "lua", "sql", "matlab", "bash", "shell"]:
                if lang in user_input:
                    if lang == "c++":
                        lang = "cpp"
                    elif lang == "c#":
                        lang = "csharp"
                    elif lang == "golang":
                        lang = "go"
                    elif lang == "shell":
                        lang = "bash"
                    response = self.get_language_syntax(lang)
                    break
            else:
                response = "Please specify a language. Type 'languages' to see available languages."
        
        elif "use case" in user_input or "best for" in user_input or "language for" in user_input:
            use_cases = ["web", "mobile", "game", "data", "ai", "ml", "android", "ios", "server"]
            for use_case in use_cases:
                if use_case in user_input:
                    response = self.find_language_by_use_case(use_case)
                    break
            else:
                response = "Please specify a use case (e.g., 'web', 'mobile', 'data science', 'game development')"
        
        # RAG Commands
        elif "ask about" in user_input or "search knowledge" in user_input:
            query = user_input.replace("ask about", "").replace("search knowledge", "").strip()
            response = search_knowledge(query)
        
        elif "add knowledge" in user_input:
            content = user_input.replace("add knowledge", "").strip()
            if content:
                response = add_knowledge(content)
            else:
                response = "Please provide content to add. Usage: 'add knowledge <your content>'"
        
        elif "rag stats" in user_input or "knowledge stats" in user_input:
            response = get_rag_stats()
        
        elif "list knowledge" in user_input:
            response = list_knowledge()
        
        elif "exit" in user_input or "quit" in user_input or "bye" in user_input:
            response = "Goodbye! Have a great day!"
        
        else:
            response = (
                f"I'm {self.name}, your AI assistant with programming knowledge! "
                "I can help you with time, calculations, searches, notes, and coding in 20+ languages. "
                "Type 'help' for available commands."
            )
        
        learning_system.record_interaction(original_input, response)
        self.add_message("assistant", response)
        
        return response
    
    def get_help(self) -> str:
        """Return help information"""
        return """
Available Commands:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 General:
  - 'time' or 'date' - Get current date and time
  - 'calculate <expression>' - Perform mathematical calculations
  - 'search <query>' - Search the web (simulated)
  - 'note <content>' - Save a note
  - 'history' - View conversation history

💻 Programming Knowledge (20 Languages!):
  - 'languages' - List all available programming languages
  - 'syntax <language>' - Get syntax guide for a language
  - 'python syntax' - Show Python examples
  - 'javascript code' - Show JavaScript examples
  - 'use case <domain>' - Find languages for a use case

🧠 Learning & Training:
  - 'learning stats' or 'training' - View learning statistics
  - 'learn command: trigger -> response' - Teach custom command
  - 'set preference: key = value' - Set a preference
  - 'export knowledge' - Export learned knowledge
  - 'import knowledge' - Import learned knowledge
  - 'reset learning' - Reset all learning data

🔍 RAG Knowledge System:
  - 'ask about <topic>' - Search the knowledge base
  - 'search knowledge <query>' - Query stored documents
  - 'add knowledge <content>' - Add new information
  - 'rag stats' - View RAG system statistics
  - 'list knowledge' - Show all stored documents

🎯 Examples:
  "calculate 25 * 4"
  "python syntax"
  "languages for web development"
  "show me java examples"
  "best language for mobile apps"
  "learn command: greet -> Hello, friend!"
  "learning stats"

💡 Supported Languages:
  Python, JavaScript, Java, C++, C#, TypeScript, PHP, Go,
  Rust, Swift, Kotlin, Ruby, R, Scala, Perl, Dart, Lua,
  SQL, MATLAB, Shell/Bash

Other:
  - 'help' - Show this help message
  - 'exit', 'quit', or 'bye' - Exit the agent
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    def get_conversation_history(self) -> str:
        """Format and return conversation history"""
        if not self.conversation_history:
            return "No conversation history yet."
        
        history = "Conversation History:\n" + "-" * 50 + "\n"
        for msg in self.conversation_history[-10:]:
            role = msg["role"].upper()
            content = msg["content"]
            history += f"{role}: {content}\n"
        
        return history
    
    def run(self):
        """Main loop to run the agent interactively"""
        print(f"\n{'='*60}")
        print(f"  {self.name} - AI Agent")
        print(f"{'='*60}")
        print("Type 'help' for available commands or 'exit' to quit.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                response = self.process_command(user_input)
                print(f"\n{self.name}: {response}\n")
                
                if any(word in user_input.lower() for word in ["exit", "quit", "bye"]):
                    break
                    
            except KeyboardInterrupt:
                print(f"\n\n{self.name}: Goodbye!")
                break
            except Exception as e:
                print(f"\n{self.name}: Error - {str(e)}\n")


def main():
    """Entry point for the AI agent"""
    agent = AIAgent(name="jelly", model="gpt-4")
    agent.run()


if __name__ == "__main__":
    main()
