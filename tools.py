"""
Tools and Actions Module for AI Agent
This module contains reusable tools that can be called by the agent
"""

import os
import json
from datetime import datetime
from typing import Dict, List, Any, Optional


class Tools:
    """Collection of tools/actions for the AI agent"""
    
    @staticmethod
    def get_system_info() -> Dict[str, str]:
        """Get system information"""
        import platform
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor(),
        }
    
    @staticmethod
    def list_files(directory: str = ".") -> List[str]:
        """List files in a directory"""
        try:
            if not os.path.exists(directory):
                return [f"Error: Directory '{directory}' does not exist"]
            
            files = []
            for item in os.listdir(directory):
                full_path = os.path.join(directory, item)
                if os.path.isdir(full_path):
                    files.append(f"📁 {item}/")
                else:
                    size = os.path.getsize(full_path)
                    files.append(f"📄 {item} ({size} bytes)")
            
            return files if files else ["Directory is empty"]
        except Exception as e:
            return [f"Error: {str(e)}"]
    
    @staticmethod
    def read_file(filename: str, max_lines: int = 50) -> str:
        """Read content from a file"""
        try:
            if not os.path.exists(filename):
                return f"Error: File '{filename}' not found"
            
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()[:max_lines]
                content = ''.join(lines)
                
                if len(lines) == max_lines:
                    content += f"\n... (truncated, showing first {max_lines} lines)"
                
                return content
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    @staticmethod
    def write_file(filename: str, content: str, mode: str = 'w') -> str:
        """Write content to a file"""
        try:
            with open(filename, mode, encoding='utf-8') as f:
                f.write(content)
            return f"Successfully wrote to {filename}"
        except Exception as e:
            return f"Error writing file: {str(e)}"
    
    @staticmethod
    def create_directory(directory: str) -> str:
        """Create a new directory"""
        try:
            os.makedirs(directory, exist_ok=True)
            return f"Directory '{directory}' created successfully"
        except Exception as e:
            return f"Error creating directory: {str(e)}"
    
    @staticmethod
    def delete_file(filename: str) -> str:
        """Delete a file"""
        try:
            if not os.path.exists(filename):
                return f"Error: File '{filename}' not found"
            
            os.remove(filename)
            return f"File '{filename}' deleted successfully"
        except Exception as e:
            return f"Error deleting file: {str(e)}"
    
    @staticmethod
    def search_in_file(filename: str, search_term: str) -> str:
        """Search for a term in a file"""
        try:
            if not os.path.exists(filename):
                return f"Error: File '{filename}' not found"
            
            matches = []
            with open(filename, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    if search_term.lower() in line.lower():
                        matches.append(f"Line {line_num}: {line.strip()}")
            
            if matches:
                return f"Found {len(matches)} matches:\n" + "\n".join(matches[:10])
            else:
                return f"No matches found for '{search_term}' in {filename}"
        except Exception as e:
            return f"Error searching file: {str(e)}"
    
    @staticmethod
    def format_json(data: str) -> str:
        """Format JSON data for better readability"""
        try:
            parsed = json.loads(data)
            return json.dumps(parsed, indent=2)
        except json.JSONDecodeError as e:
            return f"Error: Invalid JSON - {str(e)}"
    
    @staticmethod
    def countdown_timer(seconds: int) -> str:
        """Create a countdown timer"""
        import time
        try:
            for i in range(seconds, 0, -1):
                print(f"⏱️  {i} seconds remaining...", end='\r')
                time.sleep(1)
            print("⏰ Time's up!                    ")
            return "Timer completed!"
        except KeyboardInterrupt:
            return "Timer cancelled"
    
    @staticmethod
    def random_number(min_val: int = 1, max_val: int = 100) -> int:
        """Generate a random number"""
        import random
        return random.randint(min_val, max_val)
    
    @staticmethod
    def word_count(text: str) -> Dict[str, int]:
        """Count words, characters, and lines in text"""
        lines = text.split('\n')
        words = text.split()
        characters = len(text)
        
        return {
            "lines": len(lines),
            "words": len(words),
            "characters": characters,
            "characters_no_spaces": len(text.replace(' ', '')),
        }
    
    @staticmethod
    def encode_decode(text: str, operation: str = "encode") -> str:
        """Encode or decode text using base64"""
        import base64
        try:
            if operation == "encode":
                encoded = base64.b64encode(text.encode('utf-8')).decode('utf-8')
                return f"Encoded: {encoded}"
            elif operation == "decode":
                decoded = base64.b64decode(text.encode('utf-8')).decode('utf-8')
                return f"Decoded: {decoded}"
            else:
                return "Error: Operation must be 'encode' or 'decode'"
        except Exception as e:
            return f"Error: {str(e)}"


class ToolRegistry:
    """Registry to manage and call tools dynamically"""
    
    def __init__(self):
        self.tools = {}
        self._register_default_tools()
    
    def _register_default_tools(self):
        """Register all default tools"""
        tools_instance = Tools()
        
        # Register static methods
        for attr_name in dir(Tools):
            if not attr_name.startswith('_'):
                attr = getattr(Tools, attr_name)
                if callable(attr):
                    self.tools[attr_name] = attr
    
    def get_tool(self, tool_name: str):
        """Get a tool by name"""
        return self.tools.get(tool_name)
    
    def list_tools(self) -> List[str]:
        """List all available tools"""
        return list(self.tools.keys())
    
    def call_tool(self, tool_name: str, *args, **kwargs) -> Any:
        """Call a tool with arguments"""
        tool = self.get_tool(tool_name)
        if tool:
            return tool(*args, **kwargs)
        else:
            return f"Error: Tool '{tool_name}' not found"


# Example usage
if __name__ == "__main__":
    # Test tools
    print("Testing Tools Module\n")
    print("=" * 60)
    
    # Test system info
    print("\n1. System Info:")
    info = Tools.get_system_info()
    for key, value in info.items():
        print(f"   {key}: {value}")
    
    # Test file listing
    print("\n2. List Files:")
    files = Tools.list_files(".")
    for file in files[:5]:
        print(f"   {file}")
    
    # Test word count
    print("\n3. Word Count:")
    sample_text = "Hello world! This is a test."
    counts = Tools.word_count(sample_text)
    print(f"   Text: '{sample_text}'")
    print(f"   Stats: {counts}")
    
    # Test random number
    print("\n4. Random Number:")
    print(f"   Generated: {Tools.random_number(1, 100)}")
    
    print("\n" + "=" * 60)
    print("Tools module loaded successfully!")
