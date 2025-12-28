"""
Learning System for AI Agent
Allows the agent to learn from interactions and improve over time
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
from collections import defaultdict


class LearningSystem:
    """System that enables the agent to learn from user interactions"""
    
    def __init__(self, data_file: str = "learning_data.json"):
        self.data_file = data_file
        self.learning_data = self._load_data()
        
    def _load_data(self) -> Dict:
        """Load learning data from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return self._initialize_data()
        return self._initialize_data()
    
    def _initialize_data(self) -> Dict:
        """Initialize empty learning data structure"""
        return {
            "user_patterns": {},  # Common user queries and preferences
            "command_frequency": {},  # How often each command is used
            "conversation_topics": {},  # Topics discussed
            "user_corrections": [],  # When user corrects the agent
            "successful_responses": [],  # Responses that led to positive outcomes
            "failed_responses": [],  # Responses that led to negative outcomes
            "custom_commands": {},  # User-defined custom commands
            "preferences": {},  # User preferences (e.g., preferred programming language)
            "training_stats": {
                "total_interactions": 0,
                "total_corrections": 0,
                "learning_score": 0.0,
                "last_updated": datetime.now().isoformat()
            }
        }
    
    def save_data(self):
        """Save learning data to file"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.learning_data, f, indent=2)
        except Exception as e:
            print(f"Error saving learning data: {e}")
    
    def record_interaction(self, user_input: str, agent_response: str, feedback: Optional[str] = None):
        """Record an interaction for learning"""
        self.learning_data["training_stats"]["total_interactions"] += 1
        
        # Extract command type
        command_type = self._extract_command_type(user_input)
        if command_type:
            self.learning_data["command_frequency"][command_type] = \
                self.learning_data["command_frequency"].get(command_type, 0) + 1
        
        # Record user pattern
        pattern_key = user_input.lower()[:50]  # First 50 chars as pattern
        if pattern_key not in self.learning_data["user_patterns"]:
            self.learning_data["user_patterns"][pattern_key] = {
                "count": 0,
                "responses": []
            }
        self.learning_data["user_patterns"][pattern_key]["count"] += 1
        
        # Record feedback if provided
        if feedback:
            if feedback.lower() in ["good", "correct", "yes", "thanks", "great"]:
                self.learning_data["successful_responses"].append({
                    "input": user_input,
                    "response": agent_response,
                    "timestamp": datetime.now().isoformat()
                })
            elif feedback.lower() in ["bad", "wrong", "no", "incorrect"]:
                self.learning_data["failed_responses"].append({
                    "input": user_input,
                    "response": agent_response,
                    "timestamp": datetime.now().isoformat()
                })
                self.learning_data["training_stats"]["total_corrections"] += 1
        
        # Update learning score
        self._update_learning_score()
        self.learning_data["training_stats"]["last_updated"] = datetime.now().isoformat()
        
        # Auto-save periodically
        if self.learning_data["training_stats"]["total_interactions"] % 10 == 0:
            self.save_data()
    
    def _extract_command_type(self, user_input: str) -> Optional[str]:
        """Extract the type of command from user input"""
        input_lower = user_input.lower()
        
        command_keywords = {
            "time": ["time", "date", "clock"],
            "calculate": ["calculate", "math", "compute"],
            "search": ["search", "find", "google"],
            "note": ["note", "save", "remember"],
            "programming": ["syntax", "code", "language", "python", "java"],
            "help": ["help", "commands"],
            "history": ["history"]
        }
        
        for cmd_type, keywords in command_keywords.items():
            if any(keyword in input_lower for keyword in keywords):
                return cmd_type
        
        return "general"
    
    def _update_learning_score(self):
        """Calculate overall learning score"""
        total = self.learning_data["training_stats"]["total_interactions"]
        corrections = self.learning_data["training_stats"]["total_corrections"]
        
        if total > 0:
            # Score improves with interactions, decreases with corrections
            base_score = min(100, total * 0.5)
            correction_penalty = corrections * 2
            self.learning_data["training_stats"]["learning_score"] = max(0, base_score - correction_penalty)
    
    def learn_custom_command(self, trigger: str, response: str):
        """Learn a new custom command"""
        self.learning_data["custom_commands"][trigger.lower()] = {
            "response": response,
            "created": datetime.now().isoformat(),
            "usage_count": 0
        }
        self.save_data()
        return f"Learned new command: '{trigger}'"
    
    def get_custom_response(self, user_input: str) -> Optional[str]:
        """Check if there's a learned custom response"""
        input_lower = user_input.lower()
        
        for trigger, data in self.learning_data["custom_commands"].items():
            if trigger in input_lower:
                data["usage_count"] += 1
                return data["response"]
        
        return None
    
    def set_preference(self, key: str, value: str):
        """Set a user preference"""
        self.learning_data["preferences"][key] = value
        self.save_data()
    
    def get_preference(self, key: str) -> Optional[str]:
        """Get a user preference"""
        return self.learning_data["preferences"].get(key)
    
    def get_most_used_commands(self, top_n: int = 5) -> List[tuple]:
        """Get the most frequently used commands"""
        sorted_commands = sorted(
            self.learning_data["command_frequency"].items(),
            key=lambda x: x[1],
            reverse=True
        )
        return sorted_commands[:top_n]
    
    def get_learning_stats(self) -> str:
        """Get formatted learning statistics"""
        stats = self.learning_data["training_stats"]
        
        output = "\n" + "="*60 + "\n"
        output += "🧠 LEARNING STATISTICS\n"
        output += "="*60 + "\n"
        output += f"Total Interactions: {stats['total_interactions']}\n"
        output += f"Total Corrections: {stats['total_corrections']}\n"
        output += f"Learning Score: {stats['learning_score']:.1f}/100\n"
        output += f"Last Updated: {stats['last_updated']}\n\n"
        
        # Most used commands
        top_commands = self.get_most_used_commands()
        if top_commands:
            output += "📊 Most Used Commands:\n"
            for cmd, count in top_commands:
                output += f"  • {cmd}: {count} times\n"
        
        # Custom commands
        if self.learning_data["custom_commands"]:
            output += f"\n🎯 Custom Commands Learned: {len(self.learning_data['custom_commands'])}\n"
            for trigger, data in list(self.learning_data["custom_commands"].items())[:5]:
                output += f"  • '{trigger}' (used {data['usage_count']} times)\n"
        
        # Preferences
        if self.learning_data["preferences"]:
            output += "\n⚙️ User Preferences:\n"
            for key, value in self.learning_data["preferences"].items():
                output += f"  • {key}: {value}\n"
        
        output += "="*60 + "\n"
        return output
    
    def suggest_improvements(self) -> str:
        """Suggest what the agent has learned to improve"""
        suggestions = []
        
        # Analyze command frequency
        top_commands = self.get_most_used_commands()
        if top_commands:
            most_used = top_commands[0][0]
            suggestions.append(f"You use '{most_used}' commands frequently. I'm optimizing for faster responses!")
        
        # Check corrections
        corrections = self.learning_data["training_stats"]["total_corrections"]
        if corrections > 5:
            suggestions.append(f"I've received {corrections} corrections and I'm learning from them.")
        
        # Learning progress
        score = self.learning_data["training_stats"]["learning_score"]
        if score < 30:
            suggestions.append("I'm still learning your preferences. Keep interacting with me!")
        elif score < 70:
            suggestions.append("I'm getting better at understanding you!")
        else:
            suggestions.append("I've learned a lot from our interactions!")
        
        return "💡 Learning Insights:\n" + "\n".join([f"  • {s}" for s in suggestions])
    
    def export_knowledge(self, filename: str = "knowledge_export.json"):
        """Export learned knowledge to a file"""
        export_data = {
            "exported_at": datetime.now().isoformat(),
            "custom_commands": self.learning_data["custom_commands"],
            "preferences": self.learning_data["preferences"],
            "stats": self.learning_data["training_stats"]
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2)
        
        return f"Knowledge exported to {filename}"
    
    def import_knowledge(self, filename: str):
        """Import learned knowledge from a file"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                import_data = json.load(f)
            
            # Merge imported data
            if "custom_commands" in import_data:
                self.learning_data["custom_commands"].update(import_data["custom_commands"])
            if "preferences" in import_data:
                self.learning_data["preferences"].update(import_data["preferences"])
            
            self.save_data()
            return f"Knowledge imported from {filename}"
        except Exception as e:
            return f"Error importing knowledge: {e}"
    
    def reset_learning(self):
        """Reset all learning data"""
        self.learning_data = self._initialize_data()
        self.save_data()
        return "Learning data has been reset"


# Global learning system instance
learning_system = LearningSystem()


# Example usage
if __name__ == "__main__":
    ls = LearningSystem()
    
    # Simulate some interactions
    ls.record_interaction("what time is it", "Current time: 14:30", "good")
    ls.record_interaction("calculate 5+5", "Result: 10", "correct")
    ls.record_interaction("python syntax", "Here's Python syntax...", "thanks")
    
    # Learn custom command
    ls.learn_custom_command("my name", "Your name is User!")
    
    # Set preference
    ls.set_preference("favorite_language", "Python")
    
    # Show stats
    print(ls.get_learning_stats())
    print("\n" + ls.suggest_improvements())
