"""
Training Module for LangGraph Agent
Provides training, evaluation, and fine-tuning capabilities
"""

import json
from typing import List, Dict, Any
from datetime import datetime
from langgraph_agent import LangGraphAgent


class AgentTrainer:
    """Train and evaluate the LangGraph agent"""
    
    def __init__(self, agent: LangGraphAgent):
        self.agent = agent
        self.training_history = []
        self.evaluation_metrics = {
            "accuracy": 0.0,
            "response_time": 0.0,
            "user_satisfaction": 0.0
        }
    
    def train_with_examples(self, training_examples: List[Dict[str, str]]):
        """Train the agent with example interactions"""
        print("\n🎓 Starting Training Session...")
        print("="*60)
        
        for idx, example in enumerate(training_examples, 1):
            user_input = example.get("input", "")
            expected_type = example.get("type", "")
            
            print(f"\n[{idx}/{len(training_examples)}] Training on: {user_input}")
            
            # Process through agent
            response = self.agent.process(user_input)
            
            # Record training result
            training_record = {
                "input": user_input,
                "expected_type": expected_type,
                "response": response,
                "timestamp": datetime.now().isoformat()
            }
            
            self.training_history.append(training_record)
            print(f"✓ Response: {response[:100]}...")
        
        print("\n" + "="*60)
        print("✅ Training session completed!")
        print(f"Total training samples: {len(self.training_history)}")
        
        # Save training history
        self._save_training_history()
    
    def evaluate(self, test_cases: List[Dict[str, Any]]) -> Dict[str, float]:
        """Evaluate agent performance"""
        print("\n📊 Evaluating Agent Performance...")
        print("="*60)
        
        correct = 0
        total = len(test_cases)
        total_time = 0
        
        for idx, test in enumerate(test_cases, 1):
            user_input = test.get("input", "")
            expected_type = test.get("type", "")
            
            print(f"\n[{idx}/{total}] Testing: {user_input}")
            
            # Measure response time
            start_time = datetime.now()
            response = self.agent.process(user_input)
            end_time = datetime.now()
            
            response_time = (end_time - start_time).total_seconds()
            total_time += response_time
            
            # Check if response matches expected type
            if self._validate_response(response, expected_type):
                correct += 1
                print(f"✓ PASS (Type: {expected_type}, Time: {response_time:.3f}s)")
            else:
                print(f"✗ FAIL (Expected: {expected_type})")
        
        # Calculate metrics
        accuracy = (correct / total) * 100 if total > 0 else 0
        avg_response_time = total_time / total if total > 0 else 0
        
        self.evaluation_metrics = {
            "accuracy": accuracy,
            "avg_response_time": avg_response_time,
            "total_tests": total,
            "passed": correct,
            "failed": total - correct
        }
        
        print("\n" + "="*60)
        print("📈 Evaluation Results:")
        print(f"  Accuracy: {accuracy:.2f}%")
        print(f"  Avg Response Time: {avg_response_time:.3f}s")
        print(f"  Tests Passed: {correct}/{total}")
        print("="*60)
        
        return self.evaluation_metrics
    
    def _validate_response(self, response: str, expected_type: str) -> bool:
        """Validate if response matches expected type"""
        response_lower = response.lower()
        
        validations = {
            "time": any(x in response for x in [":", "2025", "2024", "2026"]),
            "calculate": "result" in response_lower or any(c.isdigit() for c in response),
            "search": "search" in response_lower or "result" in response_lower,
            "note": "note" in response_lower or "saved" in response_lower,
            "programming": "syntax" in response_lower or "language" in response_lower,
            "help": "command" in response_lower or "help" in response_lower,
            "general": len(response) > 0
        }
        
        return validations.get(expected_type, True)
    
    def _save_training_history(self):
        """Save training history to file"""
        try:
            with open("training_history.json", "w", encoding="utf-8") as f:
                json.dump(self.training_history, f, indent=2)
            print(f"\n💾 Training history saved to training_history.json")
        except Exception as e:
            print(f"Error saving training history: {e}")
    
    def generate_training_report(self) -> str:
        """Generate comprehensive training report"""
        report = "\n" + "="*60 + "\n"
        report += "📋 AGENT TRAINING REPORT\n"
        report += "="*60 + "\n\n"
        
        report += f"Training Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        report += f"Agent Name: {self.agent.name}\n"
        report += f"Total Training Samples: {len(self.training_history)}\n"
        report += f"Total Interactions: {len(self.agent.training_data)}\n\n"
        
        report += "Performance Metrics:\n"
        for metric, value in self.evaluation_metrics.items():
            if isinstance(value, float):
                report += f"  • {metric}: {value:.2f}\n"
            else:
                report += f"  • {metric}: {value}\n"
        
        report += "\n" + "="*60 + "\n"
        return report
    
    def export_model(self, filename: str = "trained_agent.json"):
        """Export trained agent data"""
        model_data = {
            "agent_name": self.agent.name,
            "training_data": self.agent.training_data,
            "training_history": self.training_history,
            "evaluation_metrics": self.evaluation_metrics,
            "global_metrics": getattr(self.agent, 'global_metrics', {}),
            "exported_at": datetime.now().isoformat()
        }
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(model_data, f, indent=2)
        
        print(f"\n📦 Model exported to {filename}")


def create_training_dataset() -> List[Dict[str, str]]:
    """Create a training dataset for the agent"""
    return [
        {"input": "what time is it?", "type": "time"},
        {"input": "calculate 25 + 75", "type": "calculate"},
        {"input": "search for Python tutorials", "type": "search"},
        {"input": "note remember to buy groceries", "type": "note"},
        {"input": "show me python syntax", "type": "programming"},
        {"input": "help me", "type": "help"},
        {"input": "hello there", "type": "general"},
        {"input": "what's the date today?", "type": "time"},
        {"input": "calculate 100 / 4", "type": "calculate"},
        {"input": "search AI agents", "type": "search"},
        {"input": "save note meeting at 3pm", "type": "note"},
        {"input": "javascript examples", "type": "programming"},
        {"input": "calculate 15 * 8", "type": "calculate"},
        {"input": "show commands", "type": "help"},
        {"input": "learning stats", "type": "learning"},
    ]


def main():
    """Main training script"""
    print("\n" + "="*60)
    print("  🎓 LangGraph Agent Training System")
    print("="*60)
    
    # Initialize agent and trainer
    agent = LangGraphAgent(name="jelly")
    trainer = AgentTrainer(agent)
    
    # Create training data
    training_data = create_training_dataset()
    
    print(f"\n📚 Prepared {len(training_data)} training examples")
    
    # Train the agent
    trainer.train_with_examples(training_data)
    
    # Evaluate performance
    test_cases = training_data[:10]  # Use first 10 as test cases
    metrics = trainer.evaluate(test_cases)
    
    # Generate report
    report = trainer.generate_training_report()
    print(report)
    
    # Export trained model
    trainer.export_model("trained_jelly_agent.json")
    
    print("\n✅ Training completed successfully!")
    print("="*60)


if __name__ == "__main__":
    main()
